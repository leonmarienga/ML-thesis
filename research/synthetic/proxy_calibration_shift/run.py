"""Exact count-law integration of the prelocked synthetic calibration experiment."""
import json
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path

PROTO="e70765e21e844d3bdfc9143f14f97b47378c9678eb28eb0934dea60172b16ad7"
SCENARIOS=(
 ("exact_same",F(1,10),F(0),F(0)),
 ("exact_shift",F(1,2),F(0),F(0)),
 ("noisy_same",F(1,10),F(1,10),F(1,10)),
 ("noisy_shift",F(1,2),F(1,10),F(1,10)),
 ("noisy_degraded",F(1,2),F(1,10),F(2,5)),
)

def count_law(n,p):
    return [comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]

def rank(n):
    return (9*(n+1)+9)//10

def lane(parts):
    n=sum(n for n,_ in parts); r=rank(n)
    if r>n:
        return None
    current=[F(1)]
    for ni,p in parts:
        probs=count_law(ni,p)
        result=[F(0)]*(len(current)+ni)
        for i,a in enumerate(current):
            for j,b in enumerate(probs):
                result[i+j]+=a*b
        current=result
    if sum(current)!=1:
        raise ValueError("Configuration not a probability law")
    low=high=width=F(0)
    for k,p in enumerate(current):
        m=n-k
        if r<=m:
            cl,ch,avg=F(r,m+1),F(0),F(r,m+1)
        else:
            cl,ch,avg=F(1),F(r-m,k+1),2+F(r-m,k+1)
        low+=cl*p; high+=ch*p; width+=avg*p
    return (low,high,width)

def blend(lanes, p, fpr, fnr, only_severe=False):
    weights=[[1-fpr,fpr],[fnr,1-fnr]]
    totals=[F(0)]*3
    for s,m in enumerate((F(0),F(1)) if only_severe else (1-p,p)):
        for z,q in enumerate(weights[s]):
            point=lanes[z]
            if point is not None:
                mass=m*q
                for j,x in enumerate((1,point[s],point[2])):
                    totals[j]+=mass*x
    issue, joint, ws=totals
    return {k:(str(v) if v is not None else None) for k,v in (
      ("issuance",issue),("issued_and_covered",joint),("coverage_given_issued",joint/issue if issue else None),
      ("mean_upper_padding_given_issued",ws/issue if issue else None))}

def main():
    if sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest()!=PROTO:
        raise ValueError("Protocol differs")
    out=[]
    for s,p,fpr,fnr in SCENARIOS:
        q,nr=(F(0),F(0)) if s.startswith("exact_") else (F(1,10),F(1,10))
        g=F(1,10)
        p0=g*nr/((1-g)*(1-q)+g*nr)
        p1=g*(1-nr)/((1-g)*q+g*(1-nr))
        for n1 in (9,4):
            l0,l1=(19,p0),(n1,p1)
            pool=lane([l0,l1]); ordinary=lane([l0]); flagged=lane([l1])
            for policy,arr in (("pool",(pool,pool)),("stratify",(ordinary,flagged)),("fallback",(ordinary,flagged or pool))):
                out.append({"deployment":s,"calibration_positive_proxy_count":n1,"policy":policy,
                            "calibration_p_severe_given_z0":str(p0),"calibration_p_severe_given_z1":str(p1),
                            "all_episodes":blend(arr,p,fpr,fnr),
                            "severe_episodes":blend(arr,p,fpr,fnr,True)})
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
