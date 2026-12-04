"""Independent expected outcomes, provenance and tamper checks."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from collections import Counter

R = Path.cwd()
rows = json.loads(Path("OVERLAY.json").read_text())
with Path("PROVISIONAL_FRAME.tsv").open() as f:
    source = {r["declaration"]: r for r in csv.DictReader(f, delimiter="\t")}
assert len(rows) == len(source) == 27
assert {r["declaration"] for r in rows} == set(source)
groups = {}
for r in rows:
    key = r["declaration"]
    action = r["disposition"]
    assert r["validation_eligible"] == "NO"
    assert r["source_status"] == source[key]["cross_representation_status"]
    if action == "PURGE_TOGETHER":
        groups.setdefault(r["set_id"], set()).add(key)
    if source[key]["conservative_purge_group"] != "UNADJUDICATED":
        assert action == "PRIOR_PURGE_RETAINED"
        assert r["set_id"] == source[key]["conservative_purge_group"]
    if r["source_status"] != "MATCHED":
        assert action == "UNADJUDICATED"
assert set(map(frozenset, groups.values())) == {
    frozenset(("DR-4902-MT", "DR-4903-SD", "DR-4914-MT", "DR-4915-MT")),
    frozenset(("DR-4916-DE", "DR-4919-MA")),
}
assert {r["declaration"] for r in rows if r["disposition"] == "HOLD_LINK_UNRESOLVED"} == {
    "DR-4905-ID", "DR-4923-WI", "DR-4925-MI"}
assert {r["declaration"] for r in rows if r["disposition"] == "KEEP_COMPOSITE"} == {"DR-4909-HI"}
assert Counter(r["source_status"] for r in rows) == {"MATCHED":25, "GIS_MISSING":1, "GIS_DIFFERS":1}
with tempfile.TemporaryDirectory() as name:
    p = Path(name)
    for f in ("PROVISIONAL_FRAME.tsv", "EVIDENCE.tsv", "SOURCES.tsv"):
        (p/f).write_bytes((R/f).read_bytes())
    for file, before, after in [
        ("PROVISIONAL_FRAME.tsv", "UNOPENED", "OPENED"),
        ("EVIDENCE.tsv", "ABR;BYZ", "BOGUS"),
        ("EVIDENCE.tsv", "DR-4902-MT", "DR-4908-SC"),
        ("EVIDENCE.tsv", "KEEP_COMPOSITE", "PURGE_TOGETHER"),
    ]:
        original = (R/file).read_text()
        assert before in original
        (p/file).write_text(original.replace(before, after, 1))
        run = subprocess.run([sys.executable, "-B", "-I", str(R/"audit.py")],
                             cwd=p, text=True, capture_output=True, check=False)
        assert run.returncode != 0 and not run.stdout
        (p/file).write_text(original)
print("27 exact metadata rows; two new purge sets; 4 corruptions refused")
