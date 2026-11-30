"""Create an unexecuted, offline, archive-only thesis verification notebook."""
import argparse
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

CELLS = [
("scope", "m", """# Thesis verification: funding, physical evidence and route-policy simulation
This reader notebook checks selected archived results on the published evidence. It does not fit models, call providers, assess participant behavior, or use reserved FY2025 records. Set `ML_THESIS_EVIDENCE` to an explicitly staged directory. See the companion README for exact input pins. None of the components establishes operational effectiveness."""),
("inputs", "c", """from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from pathlib import Path
from statistics import median
import csv
import gzip
import json
import os
import subprocess
import sys

root = Path(os.environ["ML_THESIS_EVIDENCE"]).resolve(strict=True)

def read_pinned(relative, expected):
    path = (root / relative).resolve(strict=True)
    if root not in path.parents or not path.is_file():
        raise ValueError(f"Not a staged file: {relative}")
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"Evidence digest mismatch: {relative}")
    return raw

catalog_path = "research/funding_rl/funding_review_artifact_sha256.json"
verifier = "research/funding_rl/verify_funding_edition.py"
catalog = json.loads(read_pinned(catalog_path, "cfae5aebeb950cb3c4cd445b4fecd38b6b40dc707b2c542472e6703274e1d4ae"))
read_pinned(verifier, "95a718160c69d7b2226935bad49d93865468865f93237f3e8a03ea6108d71473")
assert len(catalog["sha256_by_path"]) == 56
for name, digest in catalog["sha256_by_path"].items():
    read_pinned(name, digest)

napa = json.loads(read_pinned("research/streamflow_vintage/cnrfc_napa_cohort/verified-samples.json",
    "f41a56d32e693f03ce2d28c506ce1ab17bcd9e8cddbe5ac7bd0efbf0c8499097"))
route = read_pinned("research/notice_vintage_grid/ledger.csv.gz",
    "fcccc27c11e2811c07888485cc21b0c63da7f97b5469f336bc2df8b337ecb3a2")
route_reference = json.loads(read_pinned("research/notice_vintage_grid/summary.json",
    "bbc402afa051abc6bc252885a94e4a0fc6b7bfd4936baf3879b888a3c56bc73d"))
print("61 exact research input and bootstrap files checked before use.")"""),
("funding", "m", """## Archived funding results (FEMA obligations, not need)
The pinned verifier rebuilds the funding source and reconciles original, band-count, static-controller, matched-screen, reward and physical-feature summaries. FY2019–2024 windows are already examined; this is not fresh validation."""),
("funding-check", "c", """funding = json.loads(subprocess.run([sys.executable, "-I", "-S", str(root / verifier), str(root)],
    text=True, capture_output=True, check=True, timeout=90).stdout)
studies = funding["study_recomputations"]
assert (funding["chapters"], funding["artifact_hashes_verified"], funding["original_prediction_rows"]) == (6, 56, 1880)
assert studies["band_count"]["prediction_rows"] == 4888
assert studies["static"]["rows"] == 12032
assert studies["screen"]["verified_year_arm_quota_cells"] == 54
assert studies["reward_action"]["verified_case_arm_rows"] == 16168
assert studies["physical"]["verified_case_arm_rows"] == 9024
print("Funding source and selected prediction ledgers reconciled.")"""),
("napa", "m", """## Saint Helena discharge (Table T21)
Recompute the table from the pinned previously verified exact-hour sample ledger, without fetching the nine source objects. Both exports come from CNRFC; this is a comparison of the deterministic point and the ensemble median, not overall probabilistic skill. Archive modification is not release time."""),
("napa-check", "c", """def linear_quantile(sorted_values, fraction):
    pos = (len(sorted_values) - 1) * Decimal(fraction)
    i = int(pos)
    return sorted_values[i] + (pos - i) * (sorted_values[min(i+1, len(sorted_values)-1)] - sorted_values[i])

def mae(xs):
    return sum(xs) / len(xs)

episodes = defaultdict(list)
keys = set()
for row in napa["case_hours"]:
    pair = row["cycle"], row["valid_time_utc"]
    assert pair not in keys
    keys.add(pair)
    obs, det = map(Decimal, (row["observed_cfs"], row["deterministic_cfs"]))
    values = sorted(map(Decimal, row["ensemble_cfs"]))
    med = median(values)
    assert det < obs and med < obs and abs(obs-det) < abs(obs-med)
    contained = linear_quantile(values, ".1") <= obs <= linear_quantile(values, ".9")
    episodes[row["cycle"]].append((abs(obs-det), abs(obs-med), int(contained)))
assert sorted(episodes) == ["2019022612", "2023010912", "2024020412"]
assert len(keys) == 6 and all(len(seq) == 2 for seq in episodes.values())
per_episode = {key: (mae([r[0] for r in seq]), mae([r[1] for r in seq]), sum(r[2] for r in seq))
               for key, seq in episodes.items()}
fmt = lambda d: str(d.quantize(Decimal(".01"), rounding=ROUND_HALF_UP))
assert [(fmt(a), fmt(b), n) for a,b,n in per_episode.values()] == [
    ("1134.51", "1926.75", 1), ("64.45", "105.41", 2), ("419.02", "544.83", 2)]
for label, cycles, wanted in (
    ("All fixed episodes", sorted(episodes), ("539.33","859.00",5)),
    ("Fixed 2023/24 subset", sorted(episodes)[1:], ("241.73","325.12",4)),
):
    a, b, n = zip(*(per_episode[c] for c in cycles))
    pair = fmt(mae(a)), fmt(mae(b)), sum(n)
    assert pair == wanted
    print(f"{label}: {pair[0]} / {pair[1]} cfs deterministic / median MAE; inside span {pair[2]}/{2*len(cycles)}.")"""),
("roads", "m", """## Notice timing simulation
Replay the recorded decisions over 72 fictional worlds and eight slots per world. The oracle is known only within the simulation. False dispatches and missed eligible dispatches are mutually exclusive at a slot. No outcome is an actual delivery or observed road performance."""),
("roads-check", "c", """rows = list(csv.DictReader(gzip.decompress(route).decode("utf-8").splitlines()))
world_days = defaultdict(set)
for r in rows:
    world, day = int(r["world"]), int(r["day"])
    assert day not in world_days[world]
    world_days[world].add(day)
assert len(rows) == 576 and len(world_days) == 72
assert all(days == set(range(1,9)) for days in world_days.values())
for rule, expected in {"plan_binary":(200,12), "plan_class":(34,12),
        "report_class":(18,36), "fresh_report_class":(18,90)}.items():
    assert all(r[rule] in {"0","1"} and r["oracle"] in {"0","1"} for r in rows)
    prediction = [(int(r[rule]), int(r["oracle"])) for r in rows]
    counts = sum(p and not t for p,t in prediction), sum(t and not p for p,t in prediction)
    reference = route_reference["all"][rule]
    assert counts == expected == (reference["false_dispatch"], reference["missed_eligible"])
    print(f"{rule}: {counts[0]} false dispatches; {counts[1]} missed eligible slots.")"""),
("boundary", "m", """## What this does not verify
The notebook begins with pinned archives and simulation ledgers. It does not retrain the forecast or funding models, rerun the optimizer or full browser prototype, recover decision-time release proof, open embargoed FEMA outcomes, or certify the thesis for submission."""),
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    arg = parser.parse_args()
    notebook = new_notebook(
        cells=[(new_markdown_cell if kind=="m" else new_code_cell)(src,id=tag)
               for tag,kind,src in CELLS],
        metadata={"kernelspec":{"display_name":"Thesis Python 3","language":"python","name":"thesis-python"},
                  "language_info":{"name":"python"}})
    nbformat.validate(notebook)
    nbformat.write(notebook, arg.output)

if __name__ == "__main__":
    main()
