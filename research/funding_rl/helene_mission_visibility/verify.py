"""Audit recipient-agency aggregate evidence without inferring availability."""
import csv
from pathlib import Path
from datetime import date
from urllib.parse import unquote, urlparse

base=Path(__file__).parent
rows=list(csv.DictReader((base/"EDITIONS.csv").open(newline="")))
expected=[("H10","2024-10-10",19,11,27,1),
          ("H17","2024-10-17",25,17,33,1),
          ("H25","2024-10-25",33,25,33,1)]
assert len(rows)==len(expected)
assert len({r["url"] for r in rows})==3
count, offsets, report_days = [], [], []
anchor=date(2024,9,28)  # NC declaration: date-only illustration, not cohort linkage
for r,e in zip(rows,expected):
    assert (r["id"],r["status_date"],*(int(r[k]) for k in ("banner_response_day","filename_day","open","closed")))==e
    assert r["printed_time"]=="1200"
    u=urlparse(r["url"])
    assert u.scheme=="https" and u.hostname=="www.usace.army.mil"
    assert unquote(u.path).rsplit("/",1)[1].startswith(str(e[3])+"OCT2024")
    assert (r["scope"],r["timezone"],r["matched_pre_cutoff_public_receipt"],r["stable_mission_ids"])==("USACE_Helene","unknown","unknown","absent")
    count.append(e[4]+e[5])
    offsets.append((date.fromisoformat(e[1])-anchor).days)
    report_days.append(e[2])
assert count==[28,34,34] and offsets==[12,19,27]
# The report counters do not have a uniform offset to the illustrative anchor.
assert len({d-o for d,o in zip(report_days,offsets)})==2
assert [sum(o<=cut for o in offsets) for cut in (1,7,30)]==[0,0,3]
# Day 30 is a nominal date filter only. No row passes the external analyst's
# independently witnessed availability + matching scope + stable ID gate.
eligible=[r for r in rows if r["scope"]=="DR-4827" and
          r["matched_pre_cutoff_public_receipt"] not in {"","unknown"} and
          r["stable_mission_ids"]=="verified"]
assert not eligible
print("Three source transcriptions; 28/34/34 reported open-plus-closed; date-only offsets 12/19/27.")
print("Nominal edition dates on or before day 1/7/30: 0/0/3; admissible declaration-level snapshots: 0/0/0.")
