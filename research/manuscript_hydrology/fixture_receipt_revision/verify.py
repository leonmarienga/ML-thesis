"""Verify the insertion-only manuscript and reconcile new claims with exact receipts."""
from collections import Counter
import csv
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys

base, result, insertions, source_index, evidence_dir = map(Path, sys.argv[1:])
before, after = base.read_bytes(), result.read_bytes()
def digest(raw):
    return sha256(raw).hexdigest()
assert digest(before) == "6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe"

new_chunks = [s.strip().encode() for s in re.split(r"(?m)^@@ [^\n]+\n", insertions.read_text()) if s.strip()]
assert len(new_chunks) == 8
reverted = after
for chunk in new_chunks:
    item = chunk + b"\n\n"
    assert reverted.count(item) == 1
    reverted = reverted.replace(item, b"", 1)
assert reverted == before

def document(path):
    return json.loads(subprocess.run(["pandoc", "-f", "markdown", "-t", "json", str(path)],
                                     check=True, capture_output=True).stdout)
before_doc, after_doc = map(document, (base, result))
assert before_doc["meta"] == after_doc["meta"]

def count(document):
    c = Counter()
    def walk(x):
        if isinstance(x, dict):
            if x.get("t") in {"Header", "Link", "Math", "Image", "Table"}:
                c[x["t"]] += 1
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(document)
    return dict(c)

i = 0
extra = Counter()
for block in after_doc["blocks"]:
    if i < len(before_doc["blocks"]) and block == before_doc["blocks"][i]:
        i += 1
    else:
        extra[block["t"]] += 1
assert i == len(before_doc["blocks"]) == 511
assert extra == {"Header": 3, "Para": 15, "Table": 1}
old_counts, new_counts = count(before_doc), count(after_doc)
for unchanged in ("Image", "Math"):
    assert old_counts[unchanged] == new_counts[unchanged]
assert new_counts["Table"] == old_counts["Table"] + 1

def blob(content):
    return sha1(f"blob {len(content)}\0".encode() + content).hexdigest()
receipts = {}
with source_index.open() as f:
    for row in csv.DictReader(f, delimiter="\t"):
        item = evidence_dir / row["artifact"]
        raw = item.read_bytes()
        assert item.name not in receipts and blob(raw) == row["git_blob"]
        receipts[item.name] = json.loads(raw) if item.suffix == ".json" else raw.decode()
assert len(receipts) == 6

rain = receipts["rain.json"]
assert len(rain["inputs"]) == 8
assert rain["availability"] == "retrospective_only_nominal_cycles_not_publication"
area = {round(v["support_area_km2"], 2) for v in rain["inputs"].values() if v["status"] == "complete"}
assert area == {2956.09} and all(v["status"] == "complete" for v in rain["inputs"].values())
a, b = sorted(rain["two_day_totals"], key=lambda x:x["cycle"])
numeric = [f"{abs(t[key]):.2f}" for key in ("forecast_minus_sat", "forecast_minus_rnl") for t in (a,b)]
assert numeric == ["23.10", "14.93", "2.47", "5.70"]
assert b["forecast_minus_sat"] < 0 < b["forecast_minus_rnl"]
assert "no exact Ahero forecast passes" in receipts["clock.md"]
assert receipts["gao.json"]["n_page_verified_rows"] == 23 and receipts["gao.json"]["n_new_admitted_outcomes"] == 0
assert receipts["storage.json"]["interrupted_worker"] == {"postcommit_retry_recovers":True,"precommit_rolls_back":True}
assert receipts["storage.json"]["same_id_conflicts"]["workers"] == 8
assert receipts["requests.json"]["replies_checked"] == 39
v = receipts["browser.json"]["variants"]
assert sorted(x["viewport"] for x in v) == [[360, 740], [1180, 850]]
assert all(x["final_receipts"] == x["intercepted"]["simulated_failure"] == 1 for x in v)
assert receipts["requests.json"]["timed_out_primary"] is None and receipts["requests.json"]["infeasible_primary"] == [0,1]

whole = after.decode()
expected = numeric + ["2,956.09", "23 published quantities", "39 public responses", "one final receipt per viewport",
                      "91.01%", "143 reserved FY2025 outcomes", "Table T23.", "25.64 | 19.00 | 44.64",
                      "30.09 | 22.72 | 52.81", "29.29 | 38.45 | 67.74", "22.81 | 24.30 | 47.11"]
assert all(s in whole for s in expected)
assert len(re.findall(r"(?m)^## Chapter [1-6] ", whole)) == 6
print(json.dumps({"parent_sha256":digest(before),"revision_sha256":digest(after),
                  "preserved_parent_blocks":i,"added":dict(extra),"counts_before":old_counts,
                  "counts_after":new_counts,"source_receipts_verified":len(receipts),
                  "reverts_to_exact_parent":True},sort_keys=True,indent=2))
