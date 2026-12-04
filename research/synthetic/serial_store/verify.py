"""Independent product-kernel solution and exact checks of all archived outputs."""
import csv, gzip, json
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path

p=Path(__file__).resolve().parent
rows=iter(json.loads(gzip.decompress((p/"LEDGER.json.gz").read_bytes())))
def all_at(rain,u,v,change):
    rates=[u+(F(1,8) if change and t>=3 else 0) for t in range(8)]
    # A rainfall impulse from i remains upstream at t or exits at s <= t.
    left=lambda i,t:prod(1-z for z in rates[i:t+1])
    stage=[sum(rain[i]*left(i,t) for i in range(t+1)) for t in range(8)]
    # Each parcel's two transitions: first exit at s, then second exit at t.
    flow=[sum(rain[i]*left(i,s-1)*rates[s]*v*(1-v)**(t-s)
              for i in range(t+1) for s in range(i,t+1)) for t in range(8)]
    after=[sum(rain[i]*left(i,s-1)*rates[s]*(1-v)**(t-s+1)
               for i in range(t+1) for s in range(i,t+1)) for t in range(8)]
    assert all(sum(rain[:t+1])==sum(flow[:t+1])+stage[t]+after[t] for t in range(8))
    return stage[2],tuple(flow[:3]),sum(flow[3:])

grid=list(product([F(k,4) for k in (1,2,3)],repeat=2))
counts={}
with (p/"forcing.tsv").open() as file:
    for r in csv.DictReader(file,delimiter="\t"):
        stamp=r["storm"]; rain=[int(r[f"r{x}"]) for x in range(8)]
        results={key:all_at(rain,*key,False) for key in grid}
        changed={key:all_at(rain,*key,True)[2] for key in grid}
        for key,(a,prefix,q0) in results.items():
            same=sorted(k for k,v in results.items() if v[1]==prefix)
            assert same==sorted(set((key,key[::-1])))
            for phase,signal in (("outlet_only",None),("exact_storage",a),
                         ("storage_plus_minus_one",a+(1 if int(stamp)%2==0 else -1)),
                         ("storage_double_gain",a*2),("bounded_one",a+(1 if int(stamp)%2==0 else -1))):
                if signal is None:
                    use=same
                else:
                    best=min(abs(signal-results[k][0]) for k in same)
                    use=[k for k in same if (abs(signal-results[k][0])<=1 if phase=="bounded_one" else abs(signal-results[k][0])==best)]
                u,v=min(changed[k] for k in use),max(changed[k] for k in use)
                hit=u<=changed[key]<=v; present=key in use
                assert next(rows)==dict(storm=stamp,truth=list(map(str,key)),mode=phase,
                    exact_candidate_set=[list(map(str,k)) for k in use],anchor=None if signal is None else str(signal),
                    truthful=present,ordinary_total=str(q0),intervened_total_range=[str(u),str(v)],
                    change_true=str(changed[key]-q0),change_interval=[str(u-q0),str(v-q0)],covers_change=hit)
                s=counts.setdefault(phase,[0,0,0,0,0,[]])
                s[0]+=1;s[1]+=present;s[2]+=hit;s[3]+=len(use)>1;s[4]+=u<v;s[5].append(v-u)
assert next(rows,None) is None
from statistics import median
print(json.dumps({k:dict(rows=n,truth_included=truth,change_covered=cover,
                        multi_candidate=many,positive_interval_width=nonzero,
                        median_width=str(median(width)),max_width=str(max(width)))
                   for k,(n,truth,cover,many,nonzero,width) in counts.items()},indent=2,sort_keys=True))
