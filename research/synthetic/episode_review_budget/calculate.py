"""Exact planning calculation using within-episode union probabilities."""
from fractions import Fraction as F
from itertools import combinations
import csv
import sys

P = dict(zip(("A1", "A2", "B1", "B2", "C1", "D1"), map(F, (".75", ".70", ".50", ".20", ".14", ".08"))))
GRID = [F(i, 4) for i in range(5)]
RANK = sorted(P, key=lambda x: (-P[x], x))
LEAD = list(dict.fromkeys(x[0] for x in RANK))
SPREAD = [next(x for x in RANK if x[0] == g) for g in LEAD]
SPREAD += [x for x in RANK if x not in SPREAD]

def rows(s):
    return sum(P[x] for x in s)

def episodes(s, r):
    total = F(0)
    for g in LEAD:
        p = [P[x] for x in s if x[0] == g]
        if len(p) == 1:
            total += p[0]
        elif len(p) == 2:
            total += (1-r) * (sum(p) - p[0]*p[1]) + r * max(p)
    return total

def main():
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["budget", "mixture", "rule", "selected", "positive_rows", "positive_episodes", "episode_regret"])
    for k in (2, 3, 4):
        sets = list(combinations(sorted(P), k))
        def best(objective):
            return min(sets, key=lambda s: (-objective(s), -rows(s), s))
        fixed = best(lambda s: min(episodes(s, r) for r in GRID))
        for r in GRID:
            known = best(lambda s: episodes(s, r))
            for name, s in [("row_rank", RANK[:k]), ("spread", SPREAD[:k]), ("maximin", fixed), ("known_law", known)]:
                w.writerow([k, r, name, " ".join(sorted(s)), rows(s), episodes(s, r), episodes(known, r)-episodes(s, r)])

if __name__ == "__main__":
    main()
