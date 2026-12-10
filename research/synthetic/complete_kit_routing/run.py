"""Exact decision fixture with two kit components and fixed route and stock marginals."""
from itertools import product
from csv import writer
from pathlib import Path
import json,sys
M=(2,6,2,6)
I=(1,3,1,3)
P=tuple(p for p in product(range(3),repeat=6) if sum(p)==6)
L=tuple(a for a in product(*(range(p+1) for p in M)) if sum(a)==8)
balanced=(1,)*6
def outcomes(plan):
    scores=[]
    for r in range(4):
        for a in (True,False):
            v=[]
            for i in range(0,6,2):
                xa,xb=plan[i:i+2]
                arrive=lambda k:(k if r&1 else 0)+(2-k if r&2 else 0)
                v.append(min(2,arrive(xa)+a,arrive(xb)+(not a)))
            scores.append((min(v),sum(v),int(min(v)>=1),int(min(v)==2),6*r.bit_count()))
    return scores
def weights(l):
    return [p for i,a in enumerate(l) for p in (a,M[i]-a)]
def vector(out,l):
    return tuple(sum(a*b for a,b in zip(weights(l),metric)) for metric in zip(*out))
def main():
 out=Path(sys.argv[1]);out.mkdir()
 scores={(p,l):vector(outcomes(p),l) for p in P for l in L}
 assert all(scores[p,l][4]==120 for p in P for l in L)
 opt=lambda l:max(scores[p,l][:2] for p in P)
 ties=lambda mx,l:[p for p in P if scores[p,l][:2]==mx]
 robustmax=max(tuple(min(scores[p,l][i] for l in L) for i in (0,1)) for p in P)
 robust=[p for p in P if tuple(min(scores[p,l][i] for l in L) for i in (0,1))==robustmax]
 irres=ties(opt(I),I)
 winner=min(robust)
 picks={"balanced":balanced,"independent":min(irres),"robust":winner}
 with (out/'scores.csv').open('w',newline='') as f:
    w=writer(f,lineterminator='\n')
    w.writerow(('plan_route_first','type_a_masses','min_16','total_16','all_one_16','all_two_16','volume_16'))
    for p in P:
        for l in L:w.writerow((''.join(map(str,p)),''.join(map(str,l)),*scores[p,l]))
 with (out/'summary.json').open('w') as f:
    def rng(v):return [min(v),max(v)]
    z=dict(plans=len(P),laws=len(L),cells=len(scores),scale=16,robust_ties=len(robust),independent_ties=len(irres),
        joint_robust_target=list(robustmax),oracle_peak_regret_max_16={k:max(opt(l)[0]-scores[p,l][0] for l in L) for k,p in picks.items()},
        policies={k:dict(route_first=p,nominal=scores[p,I],
            across_law_ranges=[rng([scores[p,l][i] for l in L]) for i in range(5)]) for k,p in picks.items()},
        robust_tie_threshold_ranges=[rng([scores[p,l][i] for p in robust for l in L]) for i in (2,3)],
        oracle_winners=len(set(min(ties(opt(l),l)) for l in L)))
    json.dump(z,f,sort_keys=True,indent=2);f.write('\n')
if __name__=='__main__':main()
