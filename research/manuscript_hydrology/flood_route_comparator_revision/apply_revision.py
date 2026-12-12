"""Apply the T34 literature and discussion change to the exact T33 manuscript."""
import hashlib
import json
from pathlib import Path
import sys

PIN = "fb1ff81d98faa02d0b5ae0193823062a1725c835b51f4a63fe16bbcb5c0ae474"
src, out = map(Path, sys.argv[1:])
sealed = src.read_bytes()
if hashlib.sha256(sealed).hexdigest() != PIN:
    sys.exit("T33 source digest mismatch; no revision written")
text = sealed.decode("utf-8")
patch = json.loads(Path(__file__).with_name("TEXT.json").read_text(encoding="utf-8"))
parts = text.split("\n")
count = 0
def insert_before(prefix, payload):
    global count
    where = [i for i,line in enumerate(parts) if line.startswith(prefix)]
    if len(where)!=1 or not payload or parts[where[0]-1]!="":
        sys.exit(f"Anchor must be unique and follow a blank paragraph: {prefix}")
    idx=where[0]
    parts[idx:idx] = [x for p in payload for x in (p,"")]
    count += len(payload)

insert_before("## Abstract", [patch["revision_note"]])
insert_before("Risk measures such as conditional value-at-risk", patch["ch2"])
insert_before("A funding episode graph is an admission control", patch["ch5"])
insert_before("Balcik, B., & Beamon, B. M. (2008). Facility location", [patch["ref_alabbad"]])
insert_before("Mnih, V., Kavukcuoglu, K., Silver, D.", [patch["ref_kountouri"]])
if count != 8:
    sys.exit("Unexpected editorial patch count")
out.write_bytes("\n".join(parts).encode("utf-8"))
