"""Independent arithmetic validation of per-cell evidence; standard library only."""
import csv, math, sys
from collections import defaultdict
from pathlib import Path

base=Path(sys.argv[1])
key_names=("phase","family","case","regime","policy")
def key(row): return tuple(row[k] for k in key_names)
def read(n):
    with (base/n).open(newline="") as f: return list(csv.DictReader(f))
cases=read("cases.csv"); cells=read("cell_evidence.csv")
fixed={}; fold=defaultdict(list)
assert len(cases)==432 and len(cells)==11520
def val(r,k): return float(r[k])
def eq(a,b): assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10),(a,b)
for c in cells:
    subtype=(key(c),c["stage"],c["service"],c["zone"])
    assert subtype not in fixed
    fixed[subtype]=1; fold[key(c)].append(c)
    expected=val(c,"fixed_sent")*val(c,"baseline_yield")
    assert expected>=-1e-8 and expected<=val(c,"need")+1e-6
    eq(val(c,"delivered_baseline"),expected)
    for k,delta in (("delivered_10pct",.10),("delivered_25pct",.25)):
        factor=1-delta if c["high_zone"]=="True" else 1
        eq(val(c,k),factor*expected)
seen=set()
for c in cases:
    k=(key(c),c["shock_fraction"])
    assert k not in seen
    seen.add(k)
    ff=fold[key(c)]
    assert len(ff)==80
    delivered={"0":"delivered_baseline","0.1":"delivered_10pct","0.25":"delivered_25pct"}[c["shock_fraction"]]
    need=[math.fsum(val(r,"need") for r in ff if r["zone"]==str(z)) for z in range(8)]
    sv=[math.fsum(val(r,delivered) for r in ff if r["zone"]==str(z)) for z in range(8)]
    eq(val(c,"overall"),math.fsum(sv)/math.fsum(need))
    eq(val(c,"high_vulnerability"),math.fsum(sv[5:])/math.fsum(need[5:]))
    least=min(s/n for s,n in zip(sv,need))
    eq(val(c,"least_served"),least)
    zz=tuple(i for i,(s,n) in enumerate(zip(sv,need)) if abs(s/n-least)<=1e-9)
    assert c["worst_zones"]==",".join(map(str,zz))
    for stage in ("1","2"):
        eq(val(c,f"stage{stage}_sent"),math.fsum(val(r,"fixed_sent") for r in ff if r["stage"]==stage))
rr=read("rankings.csv")
assert len(rr)==36 and {r["ranking_changed"] for r in rr}=={"False"}
print("PASS: 11,520 immutable cell rows; independently recomputed 432 outcomes with stage shipments and least-zone ties; no ranking reversal in 24 shocked comparisons.")
