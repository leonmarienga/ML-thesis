import csv
from fractions import Fraction
import json
import sys

# Quarter-units.
X_CAL = (2,4,6,8,10,12)
X_EVAL = (1,3,7,9,11,13,17,19,20)
DESIGNS = {"base": (), "low": ((5,104),), "high": ((15,104),)}
PLATEAUS = {"p16":64, "p20":80, "p24":96}
CANDIDATES = ("rising", *PLATEAUS)
WORLDS = (*CANDIDATES, "slow_after_6")
ALERT = 72

def h(w, x):
    if w == "slow_after_6":
        return 8*x if x <= 6 else 48+x-6
    return min(8*x, PLATEAUS[w]) if w in PLATEAUS else 8*x

def fit(spec, seen):
    keep = [w for w in CANDIDATES if all(min(h(w,x),c) == z for (x,c),z in zip(spec,seen))]
    slope = Fraction(sum(x*z for (x,c),z in zip(spec,seen)), sum(x*x for x,c in spec))
    return keep, slope

def summary(rows):
    result = {}
    for d in DESIGNS:
        result[d] = {}
        for name in ("in_family","omitted"):
            g = [r for r in rows if r[1]==d and (r[0] in CANDIDATES)==(name=="in_family")]
            avail = [r for r in g if r[7] is not None]
            amb = [r for r in avail if r[5]<ALERT<=r[6]]
            wrong = [r for r in avail if not r[5]<ALERT<=r[6] and (r[5]>=ALERT)!=(r[3]>=ALERT)]
            def mean_abs(seq, col):
                return round(float(sum(abs(r[3]-r[col]) for r in seq)/len(seq)/4), 6) if seq else None
            result[d][name] = {
                "n": len(g), "available": len(avail),
                "covered_count": sum(r[5]<=r[3]<=r[6] for r in avail),
                "mean_width": round(sum(r[6]-r[5] for r in avail)/len(avail)/4,6) if avail else None,
                "ambiguous":len(amb), "decisive_wrong":len(wrong),
                "midpoint_mae":mean_abs(avail,7),
                "direct_mae":mean_abs(g,8), "synthetic_mae":mean_abs(g,9)}
    return result

def run():
    rows=[]
    for d,extra in DESIGNS.items():
        spec = tuple((x,48) for x in X_CAL) + extra
        for world in WORLDS:
            seen = tuple(min(h(world,x),cap) for x,cap in spec)
            ks, slope = fit(spec,seen)
            for x in X_EVAL:
                p = [h(k,x) for k in ks]
                lo, hi = (min(p),max(p)) if p else (None,None)
                rows.append((world,d,x,h(world,x),"|".join(ks),lo,hi,
                             Fraction(lo+hi,2) if p else None,slope*x,8*x))
    assert len(rows)==135
    with open("LEDGER.csv","w",newline="") as f:
        wr=csv.writer(f,lineterminator="\n")
        wr.writerow(("world","design","x","true_quarters","models","low_quarters","high_quarters","middle_quarters","direct_quarters","synthetic_quarters"))
        wr.writerows(rows)
    print(json.dumps(summary(rows),sort_keys=True,indent=2))

if __name__=="__main__":
    run()
