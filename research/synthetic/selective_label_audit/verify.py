from itertools import product
from fractions import Fraction as F
import csv
from pathlib import Path

def calculate(s):
    y=(1,)*5+(0,)*3+s[:4]+(1,)+(0,)*7+s[4:]
    p=(F(3,4),)*12+(F(1,4),)*12
    hits=sum(y[:12])
    return F(hits,12),F(hits,sum(y)),sum((t-a)**2 for t,a in zip(y,p))/len(y)

def verify():
    vectors=list(product((0,1),repeat=8))
    checked=0
    for row in csv.DictReader(Path(__file__).with_name("RESULTS.csv").open()):
        d,a,b=row["design"],row["condition_alert_or_total"],row["condition_no_alert"]
        actual=[]
        for s in vectors:
            if d=="fixed_unresolved_positives" and sum(s)!=int(a):
                continue
            if d=="audit_two_per_stratum" and (s[:2],s[4:6])!=((1,)*int(a)+(0,)*(2-int(a)),(1,)*int(b)+(0,)*(2-int(b))):
                continue
            actual.append(calculate(s))
        assert len(actual)==int(row["completions"])
        for key,values in zip(("precision","recall","brier"),zip(*actual)):
            assert (min(values),max(values))==(F(row[key+"_lo"]),F(row[key+"_hi"])),(row,key,min(values),max(values))
        indicators=set(r>=F(4,5) for _,r,_ in actual)
        assert row["recall_80_percent"]==({True}==indicators and "established" or {False}==indicators and "ruled_out" or "unresolved")
        checked+=1
    assert checked==15
    metrics_by_counts={}
    patterns={(*s[:2],*s[4:6]) for s in vectors}
    assert len(patterns)==16
    for p in patterns:
        key=sum(p[:2]),sum(p[2:])
        vals=sorted(calculate(s) for s in vectors if (*s[:2],*s[4:6]) == p)
        assert len(vals)==16
        assert vals==metrics_by_counts.setdefault(key,vals)
    print("15 design conditions verified from all 256 full assignments; 16 completions per fixed audit bit pattern.")
if __name__=="__main__":
    verify()
