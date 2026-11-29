"""Post-protocol descriptive check: pairwise sign flips within individual worlds."""
import csv,itertools,sys
from collections import defaultdict
from pathlib import Path
source,target=map(Path,sys.argv[1:3])
rows=defaultdict(dict)
for r in csv.DictReader(source.open()):
    key=tuple(r[k] for k in ("phase","family","case","regime"))
    rows[key][float(r["shock_fraction"]),r["policy"]]=r
assert len(rows)==48
pairs=tuple(itertools.combinations(sorted(("efficiency","vulnerability","maxmin")),2))
metrics=("overall","high_vulnerability","least_served")
def sign(x): return (x>1e-9)-(x< -1e-9)
out=[]
for shock in (.10,.25):
    for metric in metrics:
        for regime in ("all","normal","delay","closure"):
            loops=[v for k,v in rows.items() if regime=="all" or k[-1]==regime]
            world_flips=world_ties=0
            for v in loops:
                flip,tie=False,False
                for a,b in pairs:
                    comp=lambda h: sign(float(v[h,a][metric])-float(v[h,b][metric]))
                    before,after=comp(0.),comp(shock)
                    flip |= before*after==-1
                    tie |= before!=after and before*after==0
                world_flips += flip
                world_ties += tie
            out.append(dict(shock_fraction=shock,metric=metric,regime=regime,worlds=len(loops),
                 worlds_with_pairwise_strict_reversal=world_flips,worlds_with_any_pairwise_tie_change=world_ties))
with target.open("w",newline="") as f:
    w=csv.DictWriter(f,list(out[0]),lineterminator="\n"); w.writeheader(); w.writerows(out)
