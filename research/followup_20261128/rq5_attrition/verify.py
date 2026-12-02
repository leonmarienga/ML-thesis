from copy import deepcopy
import csv, json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

path = Path(__file__).resolve().parent
d = json.loads((path/"FIXTURE.json").read_text(), parse_float=F)
seen = set()
counts = []
with (path/"RESULTS.csv").open() as f:
    for r in csv.DictReader(f):
        name=r["mask"]
        seen.add(name)
        cols=d["masks"][name]
        assert (int(r["missing_A"]),int(r["missing_B"]))==tuple(sum(a==arm for a,_,_ in cols) for arm in "AB")
        def contrast(led):
            return (sum(map(sum,led["A"]))-sum(map(sum,led["B"])))/F(9)
        bounds=[]
        for bits in product([0,1], repeat=len(cols)):
            led=deepcopy(d)
            for (arm,i,j),fill in zip(cols,bits):
                led[arm][i][j]=fill
            bounds.append(contrast(led))
        counts.append(len(bounds))
        keep=[i for i in range(3) if all(j!=i for _,j,_ in cols)]
        diffs=[(sum(d["A"][i])-sum(d["B"][i]))/F(3) for i in keep]
        assert (F(r["lower"]),F(r["upper"]))==(min(bounds),max(bounds))
        assert F(r["zero_fill"])==bounds[0]
        assert len(diffs)==int(r["complete_pairs"])
        assert F(r["complete_pair_mean"])==sum(diffs)/len(diffs)
assert seen==set(d["masks"])
assert d["A"][2][0]==0 and sum(counts)==15
print("Verified 4 mask rows; 15 exhaustive endpoint completions; legitimate zero kept.")
