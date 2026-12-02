"""Independent grouped/bisect clock replay for the sealed value-free ledger."""
from bisect import bisect_right
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
import gzip
import json
from pathlib import Path

d=Path(__file__).resolve().parent
with gzip.open(d/"ledger.json.gz","rt",encoding="utf-8") as f:
    ledger=json.load(f)
reference=json.loads((d/"summary.json").read_text())
assert set(ledger)==set(reference)=={"ci38457511","nc73821036","us6000f02w"}
assert ledger["us6000f02w"]["canonical_id"]=="ak0219neiszm"
expected=[[1,3,3],[1,3,3],[1,4,3]]
withdrawals=0
for i,(event,x) in enumerate(sorted(ledger.items())):
    tracks=defaultdict(list)
    origin=x["origin_ms"]
    y=reference[event]
    for row in x["history"]:
        tracks[(row["source"],row["code"])].append(row)
    assert len(tracks)==y["tracks"]==4
    assert len(x["history"])==y["total_archived_entries"]
    assert sum(r["status"]=="DELETE" for r in x["history"])==y["archive_deletes"]
    first=min(r["updateTime"] for r in x["history"] if r["status"]=="UPDATE")
    assert Fraction(first-origin,1000)==Fraction(str(y["first_update_seconds_after_origin"]))
    keys={key:sorted(rows,key=lambda r:r["updateTime"]) for key,rows in tracks.items()}
    def at(seq,t):
        n=bisect_right([e["updateTime"] for e in seq],t)
        return seq[n-1] if n else None
    assert {tuple((r["source"],r["code"],r["updateTime"])) for r in x["current"]}=={
        (k[0],k[1],v[-1]["updateTime"]) for k,v in keys.items() if v[-1]["status"]=="UPDATE"}
    for cuts,num in zip(y["cutoffs"],expected[i],strict=True):
        t=origin+60_000*cuts["minutes_after_retrospective_origin"]
        status=[at(v,t) for v in keys.values()]
        a=sorted([r["source"],r["code"],r["version"],r["updateTime"]]
                 for r in status if r is not None and r["status"]=="UPDATE")
        assert a==cuts["eligible"] and len(a)==num==cuts["archive_eligible_tracks"]
        deletes=sum(r is not None and r["status"]=="DELETE" for r in status)
        assert deletes==cuts["withdrawn_tracks"]
        withdrawals+=deletes
        assert cuts["current_preferred_too_late"] and y["current_preferred"]["updateTime"]>t
    for seq in keys.values():
        for j,r in enumerate(seq):
            assert at(seq,r["updateTime"])==r
            assert at(seq,r["updateTime"]-1)==(seq[j-1] if j else None)
assert withdrawals==1
assert sum(len(e["history"]) for e in ledger.values())==137
print("137 archived rows, 9 cutoff joins and exact adjacent-time observations verified; 1 withdrawn track at selected cutoffs.")
