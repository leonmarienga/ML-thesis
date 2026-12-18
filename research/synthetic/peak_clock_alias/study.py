from collections import Counter
from fractions import Fraction as F
from itertools import combinations

VOLUME = 240
WIDTHS = (10,20,40,60)

def point(w,t):
    return F(VOLUME,w) * max(0,1-F(abs(t),w))

def cum(w,t):
    h = F(VOLUME,w)
    if t <= -w:
        return F(0)
    if t <= 0:
        return h * F((t+w)**2,2*w)
    if t < w:
        return VOLUME - cum(w,-t)
    return F(VOLUME)

def main():
    for cadence in (5,15,60):
        missed = {m: Counter() for m in ("point","mean")}
        inverted = Counter()
        peak_range = {k: [] for k in missed}
        for phase in range(cadence):
            ts = range(-180+phase,181+phase,cadence)
            peak = {m: {} for m in missed}
            for w in WIDTHS:
                instant = max(point(w,t) for t in ts)
                bins = [cum(w,b)-cum(w,a) for a,b in zip(ts,ts[1:])]
                assert sum(bins)==VOLUME and min(bins)>=0
                assert instant == point(w,min(phase,cadence-phase))
                # Direct trapezoids split at triangular knots, independent of cumulative expression.
                for (a,b),v in zip(zip(ts,ts[1:]),bins):
                    knots = [a]+[t for t in (-w,0,w) if a<t<b]+[b]
                    assert sum((point(w,x)+point(w,y))*(y-x)/2 for x,y in zip(knots,knots[1:]))==v
                peak["point"][w],peak["mean"][w] = instant,max(bins)/cadence
                for k in peak:
                    for th in (5,10,20):
                        truth = F(VOLUME,w)>=th
                        seen = peak[k][w]>=th
                        assert not seen or truth
                        missed[k][th]+=int(truth and not seen)
                    if w==10:
                        peak_range[k].append(peak[k][w])
            for k in peak:
                inverted[k]+=sum(peak[k][u]<peak[k][v] for u,v in combinations(WIDTHS,2))
        for k in ("point","mean"):
            print(cadence,k,"missed",dict(missed[k]),"reversals",inverted[k],"narrow-range",str(min(peak_range[k])),str(max(peak_range[k])))
    print("320 pulse/cadence/phase cases; each mean preserves volume")

if __name__=="__main__":
    main()
