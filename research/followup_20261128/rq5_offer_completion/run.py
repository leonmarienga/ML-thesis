from collections import Counter
from csv import DictReader, writer
from fractions import Fraction as F
from itertools import product


def mean(xs):
    return F(sum(xs),len(xs))


def ranking(scores):
    scores = sorted(scores.items(),key=lambda x:(-x[1],x[0]))
    return (" > " if scores[0][1]!=scores[1][1] else " = ").join(k for k,_ in scores[:2]) + (
        " > " if scores[1][1]!=scores[2][1] else " = ") + scores[2][0]


def main():
    with open("FIXTURE.csv",newline="",encoding="utf-8") as file:
        rows=list(DictReader(file))
    arms=[(int(r["human_only"]),int(r["ai_only"]),int(r["hybrid"]) if r["hybrid"] else None,r["accepted"]=="yes") for r in rows]
    observed=[(h,a,y,u) for h,a,y,u in arms if y is not None]
    comps=[("complete_y_minus_h",mean([y-h for h,_,y,_ in observed])),
           ("complete_y_minus_a",mean([y-a for _,a,y,_ in observed])),
           ("observed_accept_minus_decline",mean([y for _,_,y,u in observed if u])-mean([y for _,_,y,u in observed if not u]))]
    hs,ais=(mean([r[i] for r in arms]) for i in (0,1))
    groups=[[],[]]
    for x,z in product(range(101),repeat=2):
        unknown=iter((x,z))
        completed=[(next(unknown) if y is None else y,u) for _,_,y,u in arms]
        y=mean([y for y,_ in completed])
        diff=mean([y for y,u in completed if u])-mean([y for y,u in completed if not u])
        row=(y-hs,y-ais,diff,ranking({"hybrid":y,"human":hs,"ai":ais}))
        groups[0].append(row)
        if x+z==100:
            groups[1].append(row)
    with open("BOUNDS.csv","w",encoding="utf-8",newline="") as out:
        w=writer(out,lineterminator="\n"); w.writerow(("scope","metric","low","high","completions"))
        for label,value in comps:w.writerow(("observed only",label,value,value,""))
        for name,records in zip(("unrestricted","pooled total 100"),groups):
            for i,metric in enumerate(("all_y_minus_h","all_y_minus_a","accept_minus_decline")):
                w.writerow((name,metric,min(r[i] for r in records),max(r[i] for r in records),len(records)))
    with open("RANKINGS.csv","w",encoding="utf-8",newline="") as out:
        w=writer(out,lineterminator="\n"); w.writerow(("scope","ranking","attaining_completions"))
        for name,records in zip(("unrestricted","pooled total 100"),groups):
            for key,n in sorted(Counter(r[3] for r in records).items()):w.writerow((name,key,n))


if __name__=="__main__":
    main()
