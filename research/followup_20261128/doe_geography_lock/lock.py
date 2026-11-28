#!/usr/bin/env python3
"""Freeze geography from the historical landfall ledger, independent of reports."""
import csv,hashlib,sys
from pathlib import Path
a,c,out=map(Path,sys.argv[1:4])
for p,h in [(a,"7b9569cf336ce64c13057c207d79236b5de2634f61d47b3d67bed37afc807239"),(c,"e8d9e22d2269dfcac9e73ed1c806318a8c4779ec4d495e134f4dbd73f73e99be")]:
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
rows=read(a); anchors={r["event"]:r for r in rows};assert len(rows)==len(anchors)==13
cuts=read(c);assert len(cuts)==39
seen=set()
outrows=[]
for r in cuts:
    m=anchors[r["event"]]
    assert (r["anchor_utc"],r["cohort"])==(m["anchor_utc"],m["cohort"])
    key=r["event"],int(r["lead_hours"])
    assert key not in seen
    seen.add(key)
    outrows.append({**r,"primary_jurisdiction":m["jurisdiction"],"jurisdiction_rule":"first_landfall_jurisdiction_only",
           "report_geography_match":"not_evaluated","advisory_expansion_in_primary":"no"})
assert seen=={(event,lead) for event in anchors for lead in (24,48,72)}
with out.open("x",newline="") as f:
    w=csv.DictWriter(f,list(outrows[0]),lineterminator="\n");w.writeheader();w.writerows(outrows)
print("13 events, 39 prespecified cutoffs, 39 one-jurisdiction primary locks; no DOE readings.")
