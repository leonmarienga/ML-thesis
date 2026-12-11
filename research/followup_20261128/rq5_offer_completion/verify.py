from collections import Counter
from csv import DictReader
from fractions import Fraction as F


def read(file):
    with open(file,encoding="utf-8",newline="") as f:
        return list(DictReader(f))


def main():
    rows=read("FIXTURE.csv")
    assert [r["scenario"] for r in rows]==list("ABCDEF")
    assert [i for i,r in enumerate(rows) if not r["hybrid"]]==[2,5]
    assert [r["accepted"] for r in rows]==["yes","no","yes","yes","no","no"]
    h,a,y=[sum(int(r[k]) for r in rows if r[k]) for k in ("human_only","ai_only","hybrid")]
    assert (h,a,y)==(340,367,240)
    b={}
    counts={}
    for scope, sums in (("unrestricted",range(201)),("pooled total 100",[100])):
        c=Counter(); ds=[]
        for total in sums:
            low=max(0,total-100)
            high=min(100,total)
            lift_h, lift_a=F(y+total-h,6),F(y+total-a,6)
            for x in (low,high):
                ds.append((lift_h,lift_a,F(10+2*x-total,3)))
            rank=("ai > human > hybrid" if total<100 else
                  "ai > human = hybrid" if total==100 else
                  "ai > hybrid > human" if total<127 else
                  "ai = hybrid > human" if total==127 else "hybrid > ai > human")
            c[rank]+=high-low+1
        counts.update({(scope,k):v for k,v in c.items()})
        for i,k in enumerate(("all_y_minus_h","all_y_minus_a","accept_minus_decline")):
            b[scope,k]=(min(t[i] for t in ds),max(t[i] for t in ds),str(sum(c.values())))
    for k,v in (("complete_y_minus_h",F(15,4)),("complete_y_minus_a",F(0)),("observed_accept_minus_decline",F(5))):
        b["observed only",k]=(v,v,"")
    bs=read("BOUNDS.csv"); cs=read("RANKINGS.csv")
    assert len(bs)==len(b) and len(cs)==len(counts)
    assert {(r["scope"],r["metric"]):(F(r["low"]),F(r["high"]),r["completions"]) for r in bs}==b
    assert {(r["scope"],r["ranking"]):int(r["attaining_completions"]) for r in cs}==counts
    assert sum(v for (s,_),v in counts.items() if s=="unrestricted")==10201
    print("Analytic interval endpoints and ranking-region counts verified for 10,201 completions.")


if __name__=="__main__":
    main()
