"""Independent integer oracle and summary: does not import either solver or scorer."""
import csv
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
import json
from pathlib import Path

N=(3,5,7,9)
L=(2500,5000)
P=list(map(Q,("1/2","3/4","9/10")))
PATH=Path(__file__).parent/"arrival-ledger.csv"

def vals(q,factor):
    x,y=q
    a=factor[0]*x; b=factor[1]*y
    return Q(min(a,b),80_000),Q(a+b,10_000)

def combine(v,w,p):
    return tuple(p*a+(1-p)*b for a,b in zip(v,w))

def reverify():
    seen=set()
    policies=defaultdict(dict)
    for r in csv.DictReader(PATH.open()):
        n,low,p,k=int(r["stock"]),int(r["arrival_bp"]),Q(r["forecast_p"]),r["policy"]
        assert n in N and low in L and p in P and (n,low,p,k) not in seen
        seen.add((n,low,p,k))
        factors=((low,10_000),(10_000,low))
        cap=min(n,7)
        pool=[(x,y) for x in range(cap+1) for y in range(min(cap,n-x)+1)]
        def pair(q):return tuple(vals(q,a) for a in factors)
        def order(q,g):
            a,b=g(q)
            return -a,-b,sum(q),q
        def argmax(g):
            return min(pool,key=lambda q:order(q,g))
        if k=="oracle":
            expected=tuple(argmax(lambda q:vals(q,a)) for a in factors)
        else:
            if k=="nominal":
                g=lambda q:vals(q,(10_000,10_000))
            elif k=="plug_in_mean":
                mean=(p*low+(1-p)*10_000,p*10_000+(1-p)*low)
                g=lambda q:vals(q,mean)
            elif k=="expected_minimum":
                g=lambda q:combine(*pair(q),p)
            elif k=="worst_world":
                g=lambda q:tuple(map(min,zip(*pair(q))))
            elif k=="ambiguity_robust":
                g=lambda q:tuple(map(min,zip(combine(*pair(q),P[0]),combine(*pair(q),P[-1]))))
            else:raise ValueError(k)
            expected=(argmax(g),)*2
        got=tuple(tuple(map(int,r[f"world_{i}_plan"].split(":"))) for i in (1,2))
        assert got==expected,(r,expected)
        outputs=tuple(vals(q,a) for q,a in zip(got,factors))
        assert outputs==tuple((Q(r[f"world_{i}"]),Q(r[f"world_{i}_delivered"])) for i in (1,2))
        policies[n,low,p][k]=(outputs,got)
    assert len(seen)==144 and len(policies)==24
    table=defaultdict(lambda: defaultdict(list))
    comparisons=defaultdict(int)
    witness=None
    for (n,low,p),row in policies.items():
        assert len(row)==6
        def mean(k,p):return combine(*row[k][0],p)[0]
        def worst(k):return min(w[0] for w in row[k][0])
        def interval(k):return min(mean(k,pp) for pp in (P[0],P[-1]))
        for k,(out,q) in row.items():
            table[k]["forecast_mean_minimum"].append(mean(k,p))
            table[k]["worst_world_minimum"].append(worst(k))
            table[k]["forecast_mean_delivered"].append(combine(*out,p)[1])
            table[k]["true_p_1_10_mean_minimum"].append(mean(k,Q(1,10)))
            table[k]["true_p_9_10_mean_minimum"].append(mean(k,Q(9,10)))
            table[k]["interval_worst_expected_minimum"].append(interval(k))
            if k=="oracle":
                continue
            assert q[0]==q[1]
            assert mean("expected_minimum",p)>=mean(k,p)
            assert worst("worst_world")>=worst(k)
            assert interval("ambiguity_robust")>=interval(k)
            for wo in (0,1):
                assert row["oracle"][0][wo][0]>=out[wo][0]
        d=mean("expected_minimum",p)-mean("plug_in_mean",p)
        comparisons["exact_expected_strictly_beats_mean_plugin"]+=d>0
        comparisons["mean_plugin_and_exact_select_different_plans"]+=row["expected_minimum"][1]!=row["plug_in_mean"][1]
        comparisons["ambiguity_robust_strictly_loses_to_nominal_at_true_p_1_10"]+=mean("ambiguity_robust",Q(1,10))<mean("nominal",Q(1,10))
        if d and witness is None:
            witness=dict(stock=n,low=low,forecast_p=str(p),difference=str(d),
                        plugin=list(row["plug_in_mean"][1][0]),expected=list(row["expected_minimum"][1][0]))
    return dict(packets=len(policies),policy_packets=len(seen),world_scores=2*len(seen),
                infeasible_world_scores=0,comparisons=dict(comparisons),divergence_witness=witness,
                case_equal_means={k:{r:str(sum(v)/len(v)) for r,v in sorted(stats.items())} for k,stats in sorted(table.items())})

if __name__=="__main__":
    print(json.dumps(reverify(),sort_keys=True,indent=2))
