"""Replay typed-context checks for GAO-06-834, not a source of labels."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

here = Path(__file__).resolve().parent
pdf = Path(sys.argv[1]).resolve()
sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
if sha != "1648d863f00dd7553f45461e764cb83f8d2a3f2f343927ab6fa52538311aad01":
    raise ValueError("unexpected GAO PDF bytes")
raw = subprocess.run(
    ["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True, text=True
).stdout.split("\x0c")
pages = {i: " ".join(raw[i - 1].split()) for i in range(17, 21)}
rows = {}
for row in csv.DictReader((here / "SCREEN.tsv").open(), delimiter="\t"):
    key, n, anchor = row["id"], int(row["pdf_page"]), row["anchor"]
    if key in rows or anchor not in pages[n]:
        raise ValueError(f"duplicate key or missing anchor: {key}")
    m = re.match(r"\$([\d.]+) (million|billion)", anchor)
    amount = Decimal(row["usd_m"])
    if m:
        scale = 1000 if m.group(2) == "billion" else 1
        if Decimal(m.group(1)) * scale != amount:
            raise ValueError(f"wrong amount: {key}")
    elif key != "f01" or amount != 0 or row["quantity"] != "fema_approved_reimbursement":
        raise ValueError(f"nonmonetary anchor needs narrow zero semantics: {key}")
    rows[key] = row

def get(key):
    return Decimal(rows[key]["usd_m"])

assert len(rows) == 23
assert "not formally ordered through a mission assignment" in pages[17]
assert "not formally ordered through a mission assignment" in pages[20]
assert get("d05") - get("d06") == get("d04")
assert get("b03") - get("b04") == get("b02")
assert get("d04") == get("b03") and rows["d04"]["quantity"] != rows["b03"]["quantity"]
assert [get(k) for k in ("d01", "d02", "d03")] == [2200, 1700, 1100]
assert [get(k) for k in ("c01", "c02", "c03")] == [3300, 3700, 4000]
assert rows["g01"]["episode"] == rows["g02"]["episode"] == "Katrina+Rita"
assert {k for k, r in rows.items() if r["quantity"].startswith("counterparty_")} == {"u01", "e01", "e02"}
assert "February 24, 2006" in pages[18]
assert "90 days after completion" in pages[19]

# None of the summary lines has all of the required identifying fields.
fields = {"declaration_id", "assignment_id", "action_id", "signed_action_amount", "posting_time"}
assert all(not fields.issubset(r) for r in rows.values())
print(json.dumps({
    "source_sha256": sha,
    "n_page_verified_rows": len(rows),
    "typed_quantities": dict(Counter(r["quantity"] for r in rows.values())),
    "n_new_admitted_outcomes": 0,
    "approved_reimbursement_zero_is_obligation_zero": False,
    "rounded_snapshot_differences_are_postings": False,
}, indent=2, sort_keys=True))
