#!/usr/bin/env python3
"""Fictional RQ5 assignment-level permutation fixture; standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import json

# Four matched pairs of sessions with four packet scores per session.
# Outcome scores are scenario observations, not units of assignment.
PAIRS = (
    ((8, 9, 10, 9), (6, 6, 8, 8)),
    ((7, 9, 8, 8), (7, 6, 6, 5)),
    ((8, 9, 7, 8), (6, 6, 7, 7)),
    ((9, 8, 8, 7), (8, 9, 9, 8)),
)

def paired_p(differences):
    observed = abs(sum(differences))
    signs = product((-1, 1), repeat=len(differences))
    return F(sum(abs(sum(s*d for s, d in zip(sign, differences))) >= observed
                 for sign in signs), 2**len(differences))

def brute_p(signed_scores):
    """Independent direct assignment of the observed pair members."""
    n = len(signed_scores)
    actual = abs(sum(a-b for a,b in signed_scores))
    hits = 0
    for hybrid_sessions in combinations(range(2*n), n):
        if len({s//2 for s in hybrid_sessions}) != n:
            continue
        slots = set(hybrid_sessions)
        tally = sum(v if i in slots else -v
                    for i,v in enumerate(x for p in signed_scores for x in p))
        hits += abs(tally) >= actual
    return F(hits, 2**n)

def pseudo_p(diffs, copies):
    """Invalid comparator: pretend duplicated session contrasts are separate assignments."""
    levels = [0] * (sum(abs(d) for d in diffs)*copies*2 + 1)
    mid = len(levels)//2
    levels[mid] = 1
    for d in diffs*copies:
        nxt = [0]*len(levels)
        for i,value in enumerate(levels):
            if value:
                nxt[i+d] += value
                nxt[i-d] += value
        levels = nxt
    cutoff = abs(sum(diffs) * copies)
    return F(sum(k for i,k in enumerate(levels) if abs(i-mid) >= cutoff),
             2**(len(diffs)*copies))

def run():
    totals = tuple((sum(a), sum(b)) for a,b in PAIRS)
    fixed = tuple(a-b for a,b in totals)
    rows = []
    for signs in product((-1,1), repeat=len(fixed)):
        scores = tuple((a,b) if s == 1 else (b,a)
                       for (a,b),s in zip(totals,signs))
        diffs = tuple(a-b for a,b in scores)
        p = paired_p(diffs)
        assert p == brute_p(scores)
        rows.append({"assignment": list(signs), "mean_score_difference": str(
            F(sum(diffs), len(diffs)*len(PAIRS[0][0])*10)),
            "p": str(p), "invalid_p_if_quadruplicated": str(pseudo_p(diffs, 4))})
    alpha = F(1,20)
    assert len(rows) == comb(2,1)**len(fixed)
    return {"fictional": True, "sharp_null_fixture": True, "assignments": rows,
            "packets_per_session": len(PAIRS[0][0]), "sessions": 2*len(fixed),
            "alpha": str(alpha), "minimum_valid_p": str(min(F(r["p"]) for r in rows)),
            "valid_rejections": sum(F(r["p"]) <= alpha for r in rows),
            "invalid_rejections_if_quadruplicated":
                sum(F(r["invalid_p_if_quadruplicated"]) <= alpha for r in rows)}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
