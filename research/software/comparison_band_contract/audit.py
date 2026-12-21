"""Check the sealed aggregate viewer against its canonical older band scheme."""
import argparse
import bisect
import hashlib
import json
import math
import re
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("viewer", type=Path)
p.add_argument("aggregate", type=Path)
a = p.parse_args()
v, raw = a.viewer.read_bytes(), a.aggregate.read_bytes()
needle = re.search(r"^const payload = (.*);$", v.decode(), re.M)
assert needle
payload = json.loads(needle[1])
source = json.loads(raw)
aggregate_blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
old = [0, 100_000, 1_000_000, 50_000_000, 200_000_000, 500_000_000]
new = old[:-1] + [1_000_000_000]
assert source["band_lower_usd"] == old
expected_suffix = [
    "$0 to <$100K", "$100K to <$1M", "$1M to <$50M",
    "$50M to <$200M", "$200M to <$500M", "$500M and above",
]
arms = {r["id"]: r for r in source["matched_376"]}
labels, entries = 0, 0
for panel in payload["panels"]:
    for metric in panel["metrics"]:
        k = re.fullmatch(r"band([1-6])_(recall|precision|f1)", metric["key"])
        if not k:
            continue
        n, kind = int(k[1]) - 1, k[2]
        assert metric["label"].endswith(" · " + expected_suffix[n])
        labels += 1
        for item in [*metric["items"], *metric["missing"]]:
            assert item["source"]["blob"] == aggregate_blob
            m = arms[item["id"].split(":", 1)[1]]["matrix"]
            tp = m[n][n]
            obs, pred = sum(m[n]), sum(row[n] for row in m)
            num, den = {"recall": (tp, obs), "precision": (tp, pred),
                        "f1": (2 * tp, obs + pred)}[kind]
            if den == 0:
                assert item in metric["missing"]
            else:
                assert item in metric["items"]
                assert (item["numerator"], item["denominator"]) == (num, den)
                assert math.isclose(item["value"], num / den, rel_tol=0, abs_tol=1e-14)
            entries += 1
assert (labels, entries) == (36, 90)

def confusion(pairs, cut):
    m = [[0] * 6 for _ in range(6)]
    for actual, pred in pairs:
        m[bisect.bisect_right(cut, actual) - 1][bisect.bisect_right(cut, pred) - 1] += 1
    return m

def recall6(m):
    return m[5][5] / sum(m[5])

# Fictional dollars only; same old six-by-six table, different revised recall.
w1 = [(1_200_000_000, 1_100_000_000), (750_000_000, 750_000_000)]
w2 = [(1_200_000_000, 750_000_000), (750_000_000, 1_100_000_000)]
assert confusion(w1, old) == confusion(w2, old)
assert (recall6(confusion(w1, new)), recall6(confusion(w2, new))) == (1.0, 0.0)
for cut in (old, new):
    for pairs in (w1, w2):
        m = confusion(pairs, cut)
        assert sum(sum(row[3:]) for row in m[3:]) == 2
print("Viewer SHA-256:", hashlib.sha256(v).hexdigest())
print("Canonical Git aggregate blob:", aggregate_blob)
print(f"PASS: {labels} exact band labels and {entries} per-band cells recomputed")
print("PASS: same historical matrix; fictional revised Band 6 recall 1/1 vs 0/1")
print("PASS: fictional binary >=$50M classification unchanged")
