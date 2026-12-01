"""Independent joint-state and signal enumeration, including controller selection."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict
import json
import sys

P = tuple(F(k,100) for k in (95,72,53,37,18,8))
Q = tuple(F(k,100) for k in (65,79,90,93))
ACTIONS = tuple(product((0,1),repeat=2))
B0 = (None,None)
ROUNDS = tuple(combinations(range(6),3))
COSTS = (F(1,100),F(5,100),F(10,100))
MODES = ("no_check","nominal_mandatory","nominal_optional","robust_optional")


def joint(triple, policy, p, sensitivity, specificity):
    target, choices = policy
    mean = F(0)
    for world in product((0,1),repeat=3):
        prob = F(1)
        for i, actual in zip(triple,world):
            prob *= p[i] if actual else 1-p[i]
        for signal in range(1 if target is None else 2):
            signal_prob = F(1)
            if target is not None:
                true = world[triple.index(target)]
                positive = sensitivity if true else 1-specificity
                signal_prob = positive if signal else 1-positive
            penalties = 0
            for i, actual in zip(triple,world):
                act = choices[signal] if i == target else 4*P[i] > 3
                penalties += (3 if act else 1) if act != actual else 0
            mean += prob*signal_prob*penalties
    return mean


def modes(r, costs):
    quality = (F(90,100),)*2
    corners = tuple(product((Q[0],Q[3]), repeat=2))
    expected = {B0: joint(r,B0,P,*quality)}
    robust = {B0: F(0)}
    # Constant response maps included independently; positive-cost constants
    # are dominated by the strict prior rule, and do not survive selection.
    for i, act in product(r,ACTIONS):
        p = (i,act)
        expected[p] = joint(r,p,P,*quality)
        robust[p] = max(joint(r,p,P,*q)-joint(r,B0,P,*q) for q in corners)
    out = {}
    for c in costs:
        out[c] = (B0, min(tuple(expected)[1:],key=expected.get),
                  min(expected,key=lambda z:expected[z]+(c if z!=B0 else 0)),
                  min(robust,key=lambda z:robust[z]+(c if z!=B0 else 0)))
    return out


def main():
    inputs = {f"correct_{s}_{t}":(P,s,t) for s,t in product(Q,Q)}
    inputs["below_quality_bound"] = (P,F(".6"),F(".6"))
    inputs["overconfident_priors"] = (tuple(max(F(0),i-F(".15")) for i in P),F(".9"),F(".9"))
    policies = {r:modes(r,COSTS) for r in ROUNDS}
    seen = set()
    summaries = defaultdict(list)
    with open(sys.argv[1],encoding="utf-8") as fd:
        for cs, tag, method, r, i, decision, orig, raw, with_cost, delta in json.load(fd):
            c = F(cs)
            r = tuple(r)
            triple = (c,tag,method,r)
            if triple in seen:
                raise ValueError("Duplicate row")
            seen.add(triple)
            expected = policies[r][c][MODES.index(method)]
            p = (i,tuple(decision) if decision is not None else None)
            before = joint(r,B0,*inputs[tag])
            after = joint(r,p,*inputs[tag])
            adjusted = after+(c if i is not None else 0)
            if p != expected or [F(x) for x in (orig,raw,with_cost,delta)] != [before,after,adjusted,before-adjusted]:
                raise ValueError(("joint replay differs",triple,p,expected))
            summaries[(cs,tag,method)].append((i is not None,before,after,adjusted))
    total = len(COSTS)*len(inputs)*len(MODES)*len(ROUNDS)
    if len(seen) != total:
        raise ValueError("Incomplete enumeration")
    result = []
    for (c,tag,method),rows in summaries.items():
        mean = [sum(x[j] for x in rows)/len(rows) for j in (1,2,3)]
        gain = [a-d for _,a,_,d in rows]
        result.append(dict(cost=c,setting=tag,policy=method,checks=sum(x[0] for x in rows),
                           base=str(mean[0]),raw=str(mean[1]),with_cost=str(mean[2]),
                           gain=str(mean[0]-mean[2]),gain_min=str(min(gain)),gain_max=str(max(gain))))
    print(json.dumps(dict(rows=total,summary=result),sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
