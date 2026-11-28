#!/usr/bin/env python3
"""Independent clock arithmetic check and optional pinned-index-only Helene demo."""
import csv
import hashlib
import sqlite3
import sys
from pathlib import Path

d=Path(sys.argv[1])
with (d/"research-cutoffs.csv").open() as f:
    rows=list(csv.DictReader(f))
assert len(rows)==39
db=sqlite3.connect(":memory:")
for x in rows:
    z=lambda k:x[k].replace("T"," ").replace("Z","")
    q=db.execute("SELECT strftime('%Y-%m-%d %H:%M',?,?||' hours'),strftime('%Y-%m-%d %H:%M',?,'-24 hours')",
        (z("anchor_utc"),x["lead_hours"],z("research_cutoff_utc"))).fetchone()
    assert q==(z("research_cutoff_utc"),z("oldest_observation_utc_inclusive"))
print("Independent SQLite clock arithmetic: all 39 rows pass.")
if len(sys.argv)==2:
    sys.exit()
p=Path(sys.argv[2])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="e7d7e3b814567ef4d494d13f8f1a6154c02613e15ffaf162af37e3c9ddbc3a16"
with p.open() as f:
    source=[x for x in csv.DictReader(f) if x["event"]=="hurricane-helene-situation-reports"]
assert len(source)==15 and sum(bool(x["index_issue_utc"]) for x in source)==13
result=[]
for x in rows:
    if x["event"]!="Helene":continue
    y=max((y for y in source if y["index_issue_utc"] and y["index_issue_utc"]<=x["research_cutoff_utc"]),
          key=lambda r:r["index_issue_utc"])
    result.append(dict(event="Helene",research_cutoff_utc=x["research_cutoff_utc"],latest_index_issue_utc=y["index_issue_utc"],
                  edition_number=y["edition_number"],status="nominal_index_only",index_url=y["index_url"],report_url=y["report_url"]))
assert [x["edition_number"] for x in result]==["1","2","3"]
with Path(sys.argv[3]).open("x",newline="") as f:
    w=csv.DictWriter(f,list(result[0]),lineterminator="\n");w.writeheader();w.writerows(result)
print("Separate Helene nominal-index-only demo: matched editions 1, 2, 3.")
