"""Exact polygon bounds plus independent numerical LP verification."""
from fractions import Fraction as Q
from itertools import combinations, product
import json
from scipy.optimize import linprog

RATES = Q("0.6"), Q("0.2")
ERROR = Q("0.75")
THRESHOLD = Q(18)
WORLDS = {
    "nominal": (RATES, (Q(0), Q(0))),
    "bounded_sensor_error": (RATES, (Q("0.60"), Q("-0.60"))),
    "upward_drift": (RATES, (Q(2), Q(2))),
    "shifted_rates": ((Q("0.70"), Q("0.15")), (Q("0.60"), Q("-0.60"))),
}
METHODS = ("forcing_only", "one_bin", "two_bins")


def coefficients(rates, i):
    return tuple(k * (1-k)**i for k in rates)


def cumulative(rates):
    return tuple(sum(k * (1-k)**i for i in range(2, 6)) for k in rates)


def polygon_extrema(rows, cost):
    points = []
    for (a,b,c),(d,e,f) in combinations(rows, 2):
        det = a*e-b*d
        if det == 0:
            continue
        x,y = (c*e-b*f)/det, (a*f-c*d)/det
        if all(g*x+h*y <= j for g,h,j in rows):
            points.append(cost[0]*x+cost[1]*y)
    return (min(points), max(points)) if points else None


def check_lp(rows, cost, exact):
    matrix = [[float(a),float(b)] for a,b,_ in rows]
    limits = [float(c) for _,_,c in rows]
    for i, sign in enumerate((1,-1)):
        fit = linprog([float(sign*c) for c in cost], A_ub=matrix, b_ub=limits,
                      bounds=(None,None), method="highs")
        if exact is None:
            assert fit.status == 2, fit
        else:
            assert fit.success and abs(sign*fit.fun-float(exact[i])) < 1e-8, fit


def classification(interval):
    if interval is None:
        return "empty"
    lo,hi = interval
    if lo >= THRESHOLD:
        return "high"
    return "low" if hi < THRESHOLD else "indeterminate"


def run():
    out = {"units":"fictional", "checks":0, "worlds":{}, "cases":[]}
    cost = cumulative(RATES)
    assert classification((Q(18),Q(18))) == "high"
    assert classification((Q(17),Q(18))) == "indeterminate"
    for label,(rates,err) in WORLDS.items():
        stats = {m:dict(total=0, feasible=0, covered=0, high=0, low=0,
                        indeterminate=0, empty=0, wrong=0) for m in METHODS}
        widths = {m:[] for m in METHODS}
        for v,w in product((20,30,40,50,60,80), (Q(i,5) for i in range(6))):
            x,y = v*w,v*(1-w)
            true = sum(z*c for z,c in zip((x,y), cumulative(rates)))
            obs = [sum(z*c for z,c in zip((x,y), coefficients(rates,i)))+err[i]
                   for i in (0,1)]
            rows = [(Q(-1),Q(0),Q(0)),(Q(0),Q(-1),Q(0)),
                    (Q(1),Q(1),v*Q("1.2")),(Q(-1),Q(-1),-v*Q("0.8"))]
            intervals = {}
            for n,m in enumerate(METHODS):
                if n:
                    a,b = coefficients(RATES,n-1)
                    z = obs[n-1]
                    rows.extend(((a,b,z+ERROR),(-a,-b,-z+ERROR)))
                r = polygon_extrema(rows,cost)
                check_lp(rows,cost,r)
                out["checks"] += 2
                intervals[m] = r
                if r is not None and n:
                    lo,hi = intervals[METHODS[n-1]]
                    assert lo <= r[0] <= r[1] <= hi
                s = stats[m]
                c = classification(r)
                s["total"] += 1
                s[c] += 1
                s["feasible"] += r is not None
                s["covered"] += r is not None and r[0] <= true <= r[1]
                s["wrong"] += (c == "high" and true < THRESHOLD) or (c == "low" and true >= THRESHOLD)
            if all(r is not None for r in intervals.values()):
                for m,(lo,hi) in intervals.items():
                    widths[m].append(hi-lo)
            out["cases"].append(dict(world=label, volume=v, fraction=str(w),
                  observations=list(map(str,obs)), truth=str(true),
                  bounds={m:list(map(str,r)) if r is not None else None for m,r in intervals.items()}))
        for m,s in stats.items():
            s["matched_n"] = len(widths[m])
            s["matched_mean_width"] = (float(sum(widths[m])/len(widths[m]))
                                        if widths[m] else None)
            s["coverage_all"] = s["covered"]/s["total"]
            s["coverage_given_feasible"] = (s["covered"]/s["feasible"] if s["feasible"] else None)
        if label in ("nominal","bounded_sensor_error"):
            assert all(s["covered"] == s["total"] and not s["wrong"] for s in stats.values())
        out["worlds"][label]=stats
    return out


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
