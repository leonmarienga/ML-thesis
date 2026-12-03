"""Independent replay by weighting the 64 binary label states."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import csv
import sys

P = tuple(Q(n, 100) for n in (75, 70, 50, 20, 14, 8))
NAMES = ("A1", "A2", "B1", "B2", "C1", "D1")
GROUP = (0, 0, 1, 1, 2, 3)
RULES = ("row_rank", "spread", "maximin", "known_law")
GRID = [Q(j, 4) for j in range(5)]

def weights(r):
    def pair(a, b):
        joint = a*b + r*b*(1-a)
        return {(0,0): 1-a-b+joint, (0,1): b-joint, (1,0): a-joint, (1,1): joint}
    states = {z: pair(*P[:2])[z[:2]] * pair(*P[2:4])[z[2:4]] *
              (P[4] if z[4] else 1-P[4]) * (P[5] if z[5] else 1-P[5])
              for z in product((0, 1), repeat=6)}
    assert all(a >= 0 for a in states.values()) and sum(states.values()) == 1
    assert tuple(sum(w*z[i] for z, w in states.items()) for i in range(6)) == P
    return states

def scores(s, states):
    count, unique = Q(), Q()
    for z, w in states.items():
        hit = [i for i in s if z[i]]
        count += w * len(hit)
        unique += w * len(set(GROUP[i] for i in hit))
    return count, unique

def main(path):
    actual = list(csv.DictReader(Path(path).open()))
    assert len(actual) == 60
    grid = {r: weights(r) for r in GRID}
    i = 0
    for k in (2, 3, 4):
        choices = list(combinations(range(6), k))
        m = {r: {s: scores(s, dist) for s in choices} for r, dist in grid.items()}
        # combinations already in ascending tuple order; max keeps first equal key.
        robust = max(choices, key=lambda s: (min(m[r][s][1] for r in GRID), m[Q()][s][0]))
        for r in GRID:
            best = max(choices, key=lambda s: (m[r][s][1], m[r][s][0]))
            spread = (0,2,4,5)[:k]
            for rule, sel in zip(RULES, (tuple(range(k)), spread, robust, best)):
                count, unique = m[r][sel]
                a = actual[i]
                assert (int(a["budget"]), Q(a["mixture"]), a["rule"], tuple(a["selected"].split())) == (k, r, rule, tuple(NAMES[x] for x in sel))
                assert (Q(a["positive_rows"]), Q(a["positive_episodes"]), Q(a["episode_regret"])) == (count, unique, m[r][best][1]-unique)
                i += 1
    print("Independently verified 60 rows, 5 normalized 64-state laws, all 30 marginals and every policy choice.")

if __name__ == "__main__":
    main(sys.argv[1])
