"""Derive an offline evidence viewer from the exact committed undercount replay."""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import fmean

ROOT = Path(__file__).resolve().parent
HASHES = {
    "cases.csv": "0a70752065401259fbc4b2b8020aef28bf4709f5add17ea6d269d80a00db12f7",
    "paired_ranks.csv": "94db721a951419f9005bfb2e789e2eff35858d37af6c6f3ddd852e471775538a",
    "summary.json": "adb436c8937e2d05884ec5721b1fc4031567caa262fe248691284f1d394cc8cc",
}
FIELDS = ("overall", "high_vulnerability", "least_served", "reported_least_served")


def read(path, name):
    body = (path / name).read_bytes()
    if hashlib.sha256(body).hexdigest() != HASHES[name]:
        raise ValueError(f"Pinned replay hash mismatch: {name}")
    return body.decode()


def world(row):
    return tuple(row[key] for key in ("phase", "family", "case", "regime"))


def build(path):
    condition = defaultdict(dict)
    for row in csv.DictReader(read(path, "cases.csv").splitlines()):
        key = tuple(row[k] for k in ("policy", "floor", "mechanism", "severity"))
        w = world(row)
        if w in condition[key]:
            raise ValueError(f"Duplicate world: {key}, {w}")
        condition[key][w] = tuple(float(row[f]) for f in FIELDS)
    summary = json.loads(read(path, "summary.json"))
    universe = set(condition["maxmin", "0", "full", "0"])
    if len(universe) != 48 or len(condition) != 70 or any(set(s) != universe for s in condition.values()):
        raise ValueError("Incomplete or unmatched worlds")
    regimes = ("all", "normal", "delay", "closure")
    views = {r: {":".join(key): [len(vals), *map(fmean, zip(*vals))]
                 for key, sample in condition.items()
                 if (vals := [x for w, x in sample.items() if r == "all" or w[-1] == r])}
             for r in regimes}
    ranks = defaultdict(lambda: [0, 0])
    seen = set()
    for row in csv.DictReader(read(path, "paired_ranks.csv").splitlines()):
        w = world(row)
        mode, severity = row["mechanism"], row["severity"]
        if w not in universe or (w, mode, severity) in seen:
            raise ValueError("Unexpected or duplicate rank-pair world")
        seen.add((w, mode, severity))
        severity = format(float(severity), "g")
        for r in ("all", w[-1]):
            key = f"{r}:{mode}:{severity}"
            ranks[key][0] += int(row["reversals"])
            ranks[key][1] += int(row["rank_pairs"])
    if len(seen) != 336 or len(ranks) != 28:
        raise ValueError("Incomplete rank pairs")
    for row in summary["rank_summary"]:
        key = "all:{}:{:g}".format(row["mechanism"], row["severity"])
        if ranks[key] != [row["reversals"], row["rank_pairs"]]:
            raise ValueError("Rank totals disagree with replay summary")
    primary = views["all"]["maxmin:0:access:0.25"][3] - views["all"]["maxmin:0:uniform:0.25"][3]
    if abs(primary - summary["primary_access_minus_uniform_reachable_floor"]) > 1e-10:
        raise ValueError("Primary contrast does not match the replay summary")
    labels = sorted({key[:2] for key in condition}, key=lambda x: (x != ("maxmin", "0"), x))
    payload = json.dumps({"views": views, "ranks": ranks, "labels": [":".join(x) for x in labels],
                          "bootstrap": summary["bootstrap_95"]}, sort_keys=True, separators=(",", ":"))
    page = (ROOT / "template.html").read_text()
    if page.count("__VERIFIED_REPLAY__") != 1:
        raise ValueError("Template data anchor is not unique")
    return page.replace("__VERIFIED_REPLAY__", payload.replace("<", "\\u003c"))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python build.py REPLAY_OUTPUT_DIRECTORY VIEWER.html")
    Path(sys.argv[2]).write_text(build(Path(sys.argv[1])), encoding="utf-8")
