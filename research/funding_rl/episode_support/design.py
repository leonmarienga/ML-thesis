"""No inputs: exact rank admission and exact binomial evidence thresholds."""
from fractions import Fraction as F
from math import comb, ceil
import json

FLOOR=F(1,20)
LEVELS=(F(4,5),F(9,10),F(19,20))

def calibration(n,p):
    k=ceil((n+1)*p)
    return k if 1<=k<=n else None

def pval(n,m,p):
    return sum(comb(n,j)*(1-p)**j*p**(n-j) for j in range(m+1))

def thresholds():
    for p in LEVELS:
        n=next(n for n in range(1,1000) if calibration(n,p) is not None)
        vs={str(m):next(n for n in range(m+1,1000) if pval(n,m,p)<=FLOOR) for m in range(4)}
        yield str(p),dict(finite_rank_episodes=n,rank_at_minimum=calibration(n,p),validation_episodes=vs)

def copies():
    # Reading rows as independent does not create new possible episode ranks.
    out={}
    for p in LEVELS[1:]:
        hits=0
        for test in range(6):
            train=sorted(s for s in range(6) if s!=test for _ in range(6))
            k=calibration(len(train),p)
            hits+=test<=train[k-1]
        out[str(p)]=dict(naive_n=30,naive_rank=calibration(30,p),finite_valid_episode_rank=calibration(5,p),
                        distinct_groups=5,covered_exchangeable_episode_ranks=hits,total_episode_ranks=6)
    return out

def main():
    rank=calibration(9,F(9,10))
    assert rank==9
    results=dict(levels=dict(thresholds()),duplicate_control=copies(),
                 shift_control=dict(train_scores=list(range(1,10)),test_score=10,covered=10<=rank,
                                    scope="ordered stress fixture, not a stochastic forecast claim"))
    print(json.dumps(results,sort_keys=True,indent=2))

if __name__=='__main__': main()
