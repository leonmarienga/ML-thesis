"""Exact fictional identification bounds; no external reads."""
import json
from fractions import Fraction as F
from pathlib import Path


def interval(b, c, lo, hi):
    assert lo >= 0 and (hi is None or hi >= lo)
    delta = lambda y: abs(c-y) - abs(b-y)
    values = [delta(lo), b-c if hi is None else delta(hi)]
    return min(values), max(values)


def compute(a):
    result = {}
    threshold, step = a["tail_inclusive"], a["step"]
    assert threshold > 0 and all(v % step == 0 for _,b,c,y in a["rows"] for v in (b,c,y) if v is not None)
    n = len(a["rows"])
    known = [(b,c,y) for _,b,c,y in a["rows"] if y is not None and y >= threshold]
    mature = F(sum(abs(c-y)-abs(b-y) for b,c,y in known),len(known))
    for name, bounds in a["unknown_supports"].items():
        dp = {0:(0,0)}
        al = ah = 0
        rest = iter(bounds)
        for _, b, c, y in a["rows"]:
            lo, hi = (y,y) if y is not None else next(rest)
            assert lo % step == 0 and (hi is None or hi % step == 0)
            l,h = interval(b,c,lo,hi)
            al += l
            ah += h
            prev, dp = dp, {}
            parts = []
            if lo < threshold:
                parts.append((0,0,0))
            if hi is None or hi >= threshold:
                parts.append((1,*interval(b,c,max(lo,threshold),hi)))
            for k, (low,high) in prev.items():
                for selected, mn, mx in parts:
                    target = k+selected
                    x,z = low+mn, high+mx
                    if target in dp:
                        x,z = min(x,dp[target][0]), max(z,dp[target][1])
                    dp[target] = x,z
        assert next(rest, None) is None
        possible = {k:[str(F(v,k)) for v in dp[k]] for k in sorted(dp) if k}
        assert possible
        result[name] = {
            "tail_min_max": [str(min(F(v[0],k) for k,v in dp.items() if k)),str(max(F(v[1],k) for k,v in dp.items() if k))],
            "tail_by_count": possible,
            "empty_tail_possible": 0 in dp,
            "overall_min_max": [str(F(v,n)) for v in (al,ah)],
        }
    return {"mature_tail_MAE_difference":str(mature),"mature_tail_count":len(known),"cases":result}


if __name__ == "__main__":
    print(json.dumps(compute(json.loads(Path("fixture.json").read_text())),indent=2))
