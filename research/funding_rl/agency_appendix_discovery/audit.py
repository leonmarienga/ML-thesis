"""Reproduce a source audit, not a dataset or model fit."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

pdf = Path(sys.argv[1])
digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
assert digest == "b6332c15cffc96275fc3af58940ad7f3f2f6cd2aa5bc504476acabe84cfa7c14"
pdftext = subprocess.check_output(
    ["pdftotext", "-layout", str(pdf), "-"], stderr=subprocess.DEVNULL, text=True
)
flat = " ".join(pdftext.split())
for expected in ("702026", "77 staffdays", "(319 instances)",
                 "File copies of formal requests for support"):
    assert expected in flat, expected
with Path(__file__).with_name("SCREEN.tsv").open(newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
assert len(rows) == len({r["record"] for r in rows}) == 10
assert all(r["eligible"] == "no" for r in rows)
ids = [r for r in rows if r["kind"] == "declaration_metadata"]
assert {r["declaration"] for r in ids} == {
    "OK-DR-1272", "NC-DR-1292", "NC-EM-3146", "VA-DR-1293", "PA-DR-1298"
}
assert all(not r["amount"] and not r["unit"] for r in ids)
assert all(r["declaration"] == "-" for r in rows if r not in ids)
assert {r["declaration"] for r in ids if r["episode"] == "floyd_1999"} == {
    "NC-DR-1292", "NC-EM-3146", "VA-DR-1293"
}
assert {r["record"]: r["amount"] for r in rows if r["amount"]} == {
    "HQ_BALANCE": "30679607", "HQ_COUNT": "33", "SIX_STORMS": "319",
    "OK_STAFF": "77", "FLOYD_SPEND": "1080000000",
}
print(json.dumps(dict(source_sha256=digest, screening_records=len(rows),
                      declaration_identities=len(ids), floyd_identities=3,
                      eligible_signed_outcomes=0), sort_keys=True))
