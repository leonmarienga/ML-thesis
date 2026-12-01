"""Score the locked fictional route-check choice by exact marginal expectations."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

LOCK = "cd3c5a4d1946b2af504e6c900aa9a8d545c2032129f9b13fdc83be88200143fa"
P = tuple(F(n, 100) for n in (95, 72, 53, 37, 18, 8))
GRID = tuple(F(n, 100) for n in (65, 79, 90, 93))
NOMINAL = (F(9, 10),) * 2
RULES = ((0, 1), (1, 0))
MODES = ("no_check", "nominal_mandatory", "nominal_optional", "robust_optional")
COSTS = (F(1, 100), F(1, 20), F(1, 10))
CORNERS = tuple(product((GRID[0], GRID[-1]), repeat=2))


def loss(p, rule, se, sp):
    neg, pos = rule
    return 3*(1-p)*(sp*neg+(1-sp)*pos) + p*((1-se)*(1-neg)+se*(1-pos))


def base(p):
    return int(p > F(3, 4))


def default(i):
    return (base(P[i]),) * 2


def nominal_rule(i):
    p = P[i]
    return tuple(int(p*a > 3*(1-p)*b) for a,b in ((F(1,10), F(9,10)), (F(9,10), F(1,10))))


def select(round_, mode, fee):
    if mode == MODES[0]:
        return None, None
    if mode == MODES[1]:
        i = max(round_, key=lambda j: loss(P[j], default(j), *NOMINAL) -
                                      loss(P[j], nominal_rule(j), *NOMINAL))
        return i, nominal_rule(i)
    corners = CORNERS if mode == MODES[3] else (NOMINAL,)
    candidates = [(F(0), None, None)]
    for i, r in product(round_, RULES):
        gain = min(loss(P[i], default(i), se, sp)-loss(P[i],r,se,sp)-fee for se,sp in corners)
        candidates.append((gain, i, r))
    return max(candidates, key=lambda row: row[0])[1:]


def configs():
    yield from ((f"correct_{se}_{sp}", P,se,sp) for se,sp in product(GRID, repeat=2))
    yield "below_quality_bound", P,F(3,5),F(3,5)
    yield "overconfident_priors", tuple(max(F(0),p-F(3,20)) for p in P),*NOMINAL


def main():
    if sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest() != LOCK:
        raise ValueError("Protocol hash mismatch")
    ledger = []
    for fee, (label,p,se,sp), mode in product(COSTS,configs(),MODES):
        for r in combinations(range(len(P)),3):
            i, rule = select(r, mode, fee)
            initial = sum(loss(p[j], default(j), se, sp) for j in r)
            raw = initial if i is None else initial-loss(p[i],default(i),se,sp)+loss(p[i],rule,se,sp)
            adjusted = raw + (fee if i is not None else 0)
            gain = initial-adjusted
            if mode == MODES[3] and label.startswith("correct_") and gain < 0:
                raise ValueError("Claimed worst-case guarantee violated")
            ledger.append([str(fee),label,mode,list(r),i,rule,*map(str,(initial,raw,adjusted,gain))])
    print(json.dumps(ledger, separators=(",", ":")))


if __name__ == "__main__":
    main()
