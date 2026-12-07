"""Check only the threshold statements in admitted segments, not stage observations."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

base=Path(sys.argv[1])
prev,final=[json.loads(Path(p).read_bytes()) for p in sys.argv[2:]]
assert prev["candidates"]==final["candidates"]
assert prev["dated_event_keys"]==final["dated_event_keys"]
assert prev["captured_product_hours"]==408 and final["captured_product_hours"]==480
assert final["uncovered"]==[] and final["distinct_office_member_ids"]-prev["distinct_office_member_ids"]==4
assert not any(x[k] for x in (prev,final) for k in ("stage_read","public_receipt_established"))
want={(r["source_id"],r["segment"]):r for r in final["candidates"]}
seen={}
for rec in json.loads((base/"INDEX.json").read_bytes()):
    with ZipFile(base/(rec["partition"]+".body")) as z:
        for m in z.infolist():
            b=z.read(m)
            rid=m.filename+":"+sha256(b).hexdigest()
            for i,block in enumerate(b.split(b"$$")):
                if (rid,i) not in want:
                    continue
                hits=re.findall(rb"(?i)flood stage is\s+([0-9.]+)\s+feet",block)
                assert len(hits)<=1
                datum=hits[0].decode("ascii") if hits else None
                seen[rid,i]=datum
assert set(seen)==set(want)
counts=Counter(seen.values())
assert counts=={"28.0":25,None:2}
print(json.dumps({"identical_gauge_roster":True,"distinct_office_members_added":4,
                  "matching_28_ft_statements":counts["28.0"],"no_explicit_statement":counts[None],
                  "conflicting_explicit_statements":0,"local_datum_epoch_verified":False,
                  "stage_outcomes_read":False,"per_segment":[
                      {"source_id":k[0],"segment":k[1],"stated_flood_stage_ft":seen[k]} for k in sorted(seen)]},
                 sort_keys=True,indent=2))
