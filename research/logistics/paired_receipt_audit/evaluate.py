"""Exact paired receipt-audit fixture. Usage: python3 evaluate.py > RESULTS.json."""
from itertools import product
import json

ROUTES = "CXYZ"
MANIFESTS = (
    ((0, "C", 4), (0, "X", 6), (1, "Y", 3)),
    ((0, "C", 4), (0, "Y", 2), (1, "Z", 7)),
)


def receipt_subset(worlds, reports, cutoff):
    if type(cutoff) is not int:
        raise ValueError("invalid cutoff")
    known = {}
    for route, state, issue, receipt in reports:
        if route not in tuple(ROUTES) or type(state) is not int or state not in (0, 1):
            raise ValueError("invalid route or state")
        if type(issue) is not int or type(receipt) is not int or issue > receipt:
            raise ValueError("invalid clock")
        if receipt <= cutoff:
            if route in known and known[route] != state:
                raise ValueError("conflicting reports")
            known[route] = state
    subset = [w for w in worlds if all(w[k] == v for k, v in known.items())]
    if not subset:
        raise ValueError("empty support")
    return subset


def service(w):
    outputs = []
    for manifest in MANIFESTS:
        zones = [0, 0]
        assert sum(q for _, _, q in manifest) == 13
        for zone, route, qty in manifest:
            zones[zone] += w[route] * qty
        assert all(0 <= z <= 10 for z in zones)
        outputs.append((sum(zones), min(zones)))
    return outputs


def direction(lo, hi):
    if lo > 0:
        return "strict_A"
    if hi < 0:
        return "strict_B"
    if lo == hi == 0:
        return "tie"
    return "weak_A" if lo == 0 else "weak_B" if hi == 0 else "both_signs"


def summarize(worlds, metric):
    scored = [service(w) for w in worlds]
    a = [s[0][metric] for s in scored]
    b = [s[1][metric] for s in scored]
    d = [x-y for x, y in zip(a, b)]
    lo, hi = min(d), max(d)
    return dict(n=len(worlds), paired=[lo, hi], marginal=[min(a)-max(b), max(a)-min(b)],
                direction=direction(lo, hi), width=hi-lo, attained=sorted(set(d)))


def generate():
    worlds = [dict(zip(ROUTES, bits)) for bits in product((0, 1), repeat=4)]
    rows = []
    audits = []
    conditions = {"cube": lambda w: True, "coincident": lambda w: w["X"] == w["Z"],
                  "exclusive": lambda w: not w["X"] * w["Z"]}
    for support, predicate in conditions.items():
        base = list(filter(predicate, worlds))
        for metric, name in enumerate(("total", "minimum")):
            ref = summarize(base, metric)
            rows.append(dict(support=support, metric=name, audit="none", state=None, **ref))
            for route in ROUTES:
                by_route = []
                for state in (0, 1):
                    trial = receipt_subset(base, [(route, state, 3, 5)], 5)
                    late = receipt_subset(base, [(route, state, 3, 6)], 5)
                    assert summarize(late, metric) == ref
                    result = summarize(trial, metric)
                    assert result["marginal"][0] <= result["paired"][0] <= result["paired"][1] <= result["marginal"][1]
                    by_route.append(result)
                    rows.append(dict(support=support, metric=name, audit=route, state=state, **result))
                audits.append(dict(support=support, metric=name, audit=route,
                                   max_width=max(r["width"] for r in by_route),
                                   determinate=sum(r["direction"] in ("strict_A", "strict_B", "tie") for r in by_route)))
    bad = [
        ([("CC", 1, 3, 5)], 5),
        ([("X", True, 3, 5)], 5),
        ([("X", 1, 6, 5)], 5),
        ([("X", 1, 3, 5), ("X", 0, 3, 5)], 5),
        ([("X", 1, 3, 5), ("Z", 0, 3, 5)], 5),
    ]
    for reports, cutoff in bad:
        try:
            receipt_subset(list(filter(conditions["coincident"], worlds)), reports, cutoff)
        except ValueError:
            continue
        raise AssertionError("invalid reports were accepted")
    return dict(rows=rows, audits=audits)


if __name__ == "__main__":
    print(json.dumps(generate(), sort_keys=True, indent=2))
