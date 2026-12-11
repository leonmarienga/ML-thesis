"""Independent target-by-target exhaustive verifier; does not import solver."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

a = json.loads(Path("fixture.json").read_text())
r = json.loads(Path("RESULTS.json").read_text())
t,s = a["tail_inclusive"],a["step"]
cut = 150
assert cut % s == 0 and t < cut
assert all(b < cut and c < cut for _,b,c,_ in a["rows"])
assert [y for _,_,_,y in a["rows"] if y is not None] == [60,100,140,30]
checks = []
f = Fraction
for name, supports in a["unknown_supports"].items():
    groups, amin, amax = {}, None, None
    ranges, count = [], 0
    it = iter(supports)
    for _, b, c, fixed in a["rows"]:
        L,H = (fixed,fixed) if fixed is not None else next(it)
        assert L <= cut and (H is None or H <= cut)
        grid = list(range(L,(cut if H is None else H)+s,s))
        if H is None:
            assert grid[-1] >= max(b,c,t)  # beyond this, membership and delta are constant
        ranges.append(grid)
    for ys in product(*ranges):
        count += 1
        ds = [abs(y-C)-abs(y-B) for y,(_,B,C,_) in zip(ys,a["rows"],strict=True)]
        all_sum = sum(ds)
        amin = all_sum if amin is None else min(amin,all_sum)
        amax = all_sum if amax is None else max(amax,all_sum)
        tail = [d for d,y in zip(ds,ys,strict=True) if y>=t]
        k = len(tail)
        if k:
            ss = sum(tail)
            low,high = groups.get(k,(ss,ss))
            groups[k] = min(low,ss),max(high,ss)
    assert {str(k):[str(f(l,k)),str(f(h,k))] for k,(l,h) in groups.items()} == r["cases"][name]["tail_by_count"]
    assert sum(y is not None and y>=t for _,_,_,y in a["rows"]) == r["mature_tail_count"]
    assert r["mature_tail_MAE_difference"] == "-20"
    assert len(groups) > 0 and r["cases"][name]["empty_tail_possible"] is False
    vals = [f(x,k) for k,v in groups.items() for x in v]
    assert [str(min(vals)),str(max(vals))] == r["cases"][name]["tail_min_max"]
    assert [str(f(x,len(a["rows"]))) for x in (amin,amax)] == r["cases"][name]["overall_min_max"]
    checks.append(f"{name}: {count} completions; matched counts {sorted(groups)}")
cases = r["cases"]
key = list(cases)
assert cases[key[-2]] != cases[key[-1]]
assert cases[key[-3]] == cases[key[-1]]
for k1,k2 in zip(key[:3],key[1:4]):
    for field in ("tail_min_max","overall_min_max"):
        lo,hi = map(f,cases[k1][field])
        l,h = map(f,cases[k2][field])
        assert lo <= l <= h <= hi
for line in checks:
    print(line)
print("Independent exhaustive verification passed.")
