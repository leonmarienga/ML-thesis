"""Target-free episode overlap screen. A clean result is conditional on edge audit."""
import json
import sys
from pathlib import Path

def parse_manifest(raw):
    def distinct(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("duplicate JSON key")
            obj[key] = value
        return obj
    return json.loads(raw, object_pairs_hook=distinct)


def screen(case):
    if set(case) != {"id", "basis", "roles", "confirmed", "possible"}:
        raise ValueError("unexpected case fields")
    roles = case["roles"]
    if not roles or not set(roles.values()) <= {"fit", "calibration", "held", "outside"}:
        raise ValueError("unknown role")
    seen = set()
    for edges in (case["confirmed"], case["possible"]):
        for a, b in edges:
            key = frozenset((a, b))
            if a == b or a not in roles or b not in roles or key in seen:
                raise ValueError("invalid or duplicate link")
            seen.add(key)

    def components(edges):
        parent = {x: x for x in roles}

        def root(x):
            while x != parent[x]:
                x = parent[x]
            return x

        for a, b in edges:
            parent[root(a)] = root(b)
        groups = {}
        for x in sorted(roles):
            groups.setdefault(root(x), []).append(x)
        return {x: tuple(g) for g in groups.values() for x in g}

    floor = components(case["confirmed"])
    ceiling = components(case["confirmed"] + case["possible"])
    held = sorted(x for x in roles if roles[x] == "held")
    contaminated = lambda group: any(roles[x] in {"fit", "calibration"} for x in group)
    decisions = {}
    for x in held:
        if contaminated(floor[x]):
            status = "reject_confirmed_overlap"
        elif contaminated(ceiling[x]):
            status = "quarantine_possible_overlap"
        else:
            status = "no_overlap_within_manifest"
        decisions[x] = status
    eligible = [x for x in held if decisions[x] == "no_overlap_within_manifest"]
    return {
        "id": case["id"], "status_by_held": decisions,
        "conditional_held_group_range": [
            len({ceiling[x] for x in eligible}), len({floor[x] for x in eligible})
        ],
    }

if __name__ == "__main__":
    cases = parse_manifest(Path(sys.argv[1]).read_bytes())
    if len({c["id"] for c in cases}) != len(cases):
        raise ValueError("duplicate case identity")
    print(json.dumps([screen(c) for c in cases], indent=2, sort_keys=True))
