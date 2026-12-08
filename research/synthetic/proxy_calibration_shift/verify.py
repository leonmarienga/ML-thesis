"""Alternate exact integration over the CDF at a future residual."""
import json
import sys
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=None)
def integrate_undercount(prob, k, region):
    # polynomials for counts j<k, given the uniform test residual parameter t
    law=[[Q(1)]]+[[] for _ in range(k-1)]
    for pi in prob:
        a,b=(Q(0),1-pi) if region==0 else ((1-pi,Q(0)) if region==1 else (1-pi,pi))
        nxt=[[Q(0)]*(len(law[0])+1) for _ in law]
        for j,poly in enumerate(law):
            for degree,co in enumerate(poly):
                nxt[j][degree]+=co*(1-a)
                nxt[j][degree+1]-=co*b
                if j+1<k:
                    nxt[j+1][degree]+=co*a
                    nxt[j+1][degree+1]+=co*b
        law=nxt
    return sum(co/Q(power+1) for row in law for power,co in enumerate(row))

@lru_cache(maxsize=None)
def width_and_cover(prob):
    n=len(prob)
    r=next(i for i in range(1,n+2) if 10*i>=9*(n+1))
    if r>n:
        return None
    low,gap,high=[integrate_undercount(prob,r,z) for z in range(3)]
    return (low,high,low+gap+high)

def need(v, why):
    if not v:
        raise ValueError(why)

def main(p):
    rows=json.loads(p.read_text(encoding="utf-8"))
    roster=set()
    laws={
      "exact_same":(Q(1,10),Q(0),Q(0)),
      "exact_shift":(Q(1,2),Q(0),Q(0)),
      "noisy_same":(Q(1,10),Q(1,10),Q(1,10)),
      "noisy_shift":(Q(1,2),Q(1,10),Q(1,10)),
      "noisy_degraded":(Q(1,2),Q(1,10),Q(2,5)),
    }
    for row in rows:
        dep,n,h=row["deployment"],row["calibration_positive_proxy_count"],row["policy"]
        need(n in (9,4) and h in ("pool","stratify","fallback") and (dep,n,h) not in roster,"Bad roster")
        roster.add((dep,n,h))
        # Historical confusion table at prevalence 1/10 (ordinary vs severe).
        prob0,prob1=(Q(0),Q(1)) if dep.startswith("exact") else (Q(1,82),Q(1,2))
        need(Q(row["calibration_p_severe_given_z0"])==prob0 and Q(row["calibration_p_severe_given_z1"])==prob1,"Calibration law")
        w0,w1=(prob0,)*19,(prob1,)*n
        pool=width_and_cover(w0+w1)
        thresh=(pool,pool) if h=="pool" else (width_and_cover(w0),width_and_cover(w1))
        if h=="fallback" and thresh[1] is None:
            thresh=(thresh[0],pool)
        p,fpr,fnr=laws[dep]
        for target in ("all_episodes","severe_episodes"):
            cells= ((0,0,(1-p)*(1-fpr)),(0,1,(1-p)*fpr),(1,0,p*fnr),(1,1,p*(1-fnr))) if target=="all_episodes" else ((1,0,fnr),(1,1,1-fnr))
            active=[(s,z,m) for s,z,m in cells if thresh[z] is not None and m]
            issue=sum((m for _,_,m in active),Q(0))
            cover=sum((m*thresh[z][s] for s,z,m in active),Q(0))
            pad=sum((m*thresh[z][2] for _,z,m in active),Q(0))
            wanted={"issuance":issue,"issued_and_covered":cover,"coverage_given_issued":cover/issue if issue else None,
                    "mean_upper_padding_given_issued":pad/issue if issue else None}
            got=row[target]
            need(got=={k:str(v) if v is not None else None for k,v in wanted.items()},f"Disagree: {dep},{n},{h},{target}")
            if dep.startswith("exact") and h=="stratify" and n==9:
                need(issue==1 and cover==Q(9,10),"Exact Z analytic reference")
            if dep.startswith("exact") and h=="stratify" and n==4 and target=="severe_episodes":
                need(issue==0 and wanted["coverage_given_issued"] is None,"Abstention reference")
    need(len(roster)==len(laws)*2*3,"Missing rows")
    print(json.dumps({"method":"exact independent CDF integration","rows":len(roster),"rational_or_null_metrics":8*len(roster),
                      "includes_exact_proxy_and_abstention_controls":True},sort_keys=True))

if __name__=="__main__":
    main(Path(sys.argv[1]))
