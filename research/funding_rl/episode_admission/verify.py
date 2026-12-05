"""Verify decision rules by enumerating every realization of each pending-link set."""
import itertools
import json
import runpy
from pathlib import Path

directory = Path(__file__).resolve().parent
cases = json.loads((directory / "CASES.json").read_bytes())
results = json.loads((directory / "RESULTS.json").read_bytes())
impl = runpy.run_path(str(directory / "screen.py"))
screen = impl["screen"]

def grow(node, edges):
    reached = {node}
    while True:
        new = reached | {b for a, b in edges if a in reached} | {a for a, b in edges if b in reached}
        if new == reached:
            return frozenset(new)
        reached = new

total = 0
for c, r in zip(cases, results, strict=True):
    assert c["id"] == r["id"]
    roles = c["roles"]
    held = sorted(x for x in roles if roles[x] == "held")
    roles_to_exclude = {x for x in roles if roles[x] in {"fit", "calibration"}}
    worlds = []
    for bits in itertools.product((False, True), repeat=len(c["possible"])):
        edges = c["confirmed"] + [e for e, take in zip(c["possible"], bits) if take]
        worlds.append({x: grow(x, edges) for x in held})
    total += len(worlds)
    statuses = {}
    for x in held:
        bad = [bool(w[x] & roles_to_exclude) for w in worlds]
        statuses[x] = ("reject_confirmed_overlap" if all(bad) else
                       "quarantine_possible_overlap" if any(bad) else
                       "no_overlap_within_manifest")
    eligible = [x for x in held if statuses[x] == "no_overlap_within_manifest"]
    counts = [len({w[x] for x in eligible}) for w in worlds]
    assert r["status_by_held"] == statuses
    assert r["conditional_held_group_range"] == [min(counts), max(counts)]

c = cases[0]
for bad in (
    {**c, "amount": 1},
    {**c, "possible": [list(reversed(c["confirmed"][0]))]},
    {**c, "possible": [["DR-957-GU", "UNLISTED"]]},
    {**c, "roles": {"DR-955-FL": "unknown"}},
):
    try:
        screen(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid manifest accepted")
try:
    impl["parse_manifest"]('{"DR-955-FL":"fit","DR-955-FL":"held"}')
except ValueError:
    pass
else:
    raise AssertionError("duplicate JSON key accepted")
print(f"{len(cases)} fixtures, {total} complete link realizations, 5 refusal tests")
