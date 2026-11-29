"""Exact, synthetic single-stage decision and evaluation, stdlib only."""
import csv
import itertools
import random
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

SEEDS = (271828, 314159, 161803)


def floor(x, demand):
    return min(F(1), *(F(a, b) for a, b in zip(x, demand, strict=True)))


def choices(caps, stock):
    for a in range(min(caps[0], stock) + 1):
        for b in range(min(caps[1], stock-a) + 1):
            for c in range(min(caps[2], stock-a-b) + 1):
                yield a, b, c


def decisions(r, u, caps, stock):
    # Saturating each single-coordinate ratio at one also handles oversupply.
    tables = [[tuple(min(F(1), F(j, d)) for j in range(c+1))
               for c, d in zip(caps, demand)] for demand in (r, u)]
    best = [None, None]
    selected = [None, None]
    for x in choices(caps, stock):
        tie = (sum(min(a,b) for a,b in zip(x, r)), -sum(x), tuple(-a for a in x))
        for k, ratios in enumerate(tables):
            key = (min(ratios[i][a] for i, a in enumerate(x)), *tie)
            if best[k] is None or key > best[k]:
                best[k], selected[k] = key, x
    return selected


def checks():
    # No missingness.
    a, b = decisions((3,4,5), (3,4,5), (4,4,4), 7)
    assert a == b
    # A misspecified ceiling can produce a false positive for a 50% floor.
    assert floor((5,5), (10,10)) == F(1,2) > floor((5,5), (10,13))
    # Exhaustively verify both tight endpoints against explicitly enumerated corners and interiors.
    for r in itertools.product((1,2), repeat=2):
        for m in itertools.product(range(3), repeat=2):
            u = tuple(a+b for a,b in zip(r,m))
            for x in itertools.product(range(5), repeat=2):
                values = [floor(x,d) for d in itertools.product(*(range(a,b+1) for a,b in zip(r,u)))]
                assert (floor(x,u),floor(x,r)) == (min(values),max(values))


def generate():
    for seed in SEEDS:
        rng = random.Random(seed)
        for idx in range(100):
            r = tuple(rng.randint(3,18) for _ in range(3))
            caps = tuple(rng.randint(4,18) for _ in range(3))
            stock = rng.randint(9,27)
            m = [2,6,12]
            rng.shuffle(m)
            u = tuple(a+b for a,b in zip(r,m))
            need = tuple(a+rng.randint(0,b) for a,b in zip(r,m))
            excess = rng.randint(1,8)
            invalid = tuple(a+(excess if b==12 else 0) for a,b in zip(need,m))
            a,b = decisions(r,u,caps,stock)
            for regime, d in (("valid",need),("boundary",u),("invalid",invalid)):
                row = {"seed":seed,"world":idx,"regime":regime,"decision_changed":int(a!=b)}
                for field, values in (("R",r),("M",m),("D",d),("cap",caps),("x_A",a),("x_B",b)):
                    row.update({f"{field}{i}": x for i,x in enumerate(values,1)})
                row["stock"] = stock
                for policy,x in (("A",a),("B",b)):
                    assert sum(x) <= stock and all(0 <= p <= q for p,q in zip(x,caps))
                    observed,lo,hi = floor(x,d),floor(x,u),floor(x,r)
                    if regime != "invalid":
                        assert lo <= observed <= hi
                    if regime == "boundary":
                        assert observed == lo
                    over = int(hi > observed)
                    failure = int(lo > observed)
                    for metric,value in (("floor",observed),("lower",lo),("upper",hi),("width",hi-lo),
                                         ("overall", F(sum(min(p,q) for p,q in zip(x,d)),sum(d))),
                                         ("over",over),("failure",failure),("cert50",int(lo>=F(1,2))),
                                         ("false50",int(lo>=F(1,2) and observed<F(1,2)))):
                        row[f"{policy}_{metric}"] = value
                yield row


def summarize(rows):
    for regime in ("valid","boundary","invalid"):
        for seed in (*SEEDS, "all"):
            g = [r for r in rows if r["regime"]==regime and (seed == "all" or r["seed"] == seed)]
            diffs = [r["B_floor"]-r["A_floor"] for r in g]
            count = Counter((d>0)-(d<0) for d in diffs)
            result = {"regime":regime,"seed":seed,"n":len(g),"changed":sum(r["decision_changed"] for r in g),
                      "B_better":count[1],"tied":count[0],"B_worse":count[-1]}
            for policy in ("A","B"):
                for metric in ("floor","lower","upper","width","overall","over","failure","cert50","false50"):
                    key = f"{policy}_{metric}"
                    total = sum(r[key] for r in g)
                    result[key] = str(total) if metric in ("over","failure","cert50","false50") else f"{float(total/len(g)):.9f}"
            for metric in ("floor","overall"):
                result[f"B_minus_A_{metric}"] = f"{float(sum(r['B_'+metric]-r['A_'+metric] for r in g)/len(g)):.9f}"
            yield result


def write_csv(path, rows):
    with path.open("w", newline="") as out:
        w = csv.DictWriter(out, fieldnames=tuple(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    checks()
    target = Path(sys.argv[1])
    target.mkdir(exist_ok=True)
    rows = list(generate())
    assert len(rows) == 900
    write_csv(target/"worlds.csv",rows)
    write_csv(target/"summary.csv", list(summarize(rows)))
    print("900 paired world-regimes; 1,200 valid/boundary dispatch checks and 600 exact lower-endpoint checks passed.")
