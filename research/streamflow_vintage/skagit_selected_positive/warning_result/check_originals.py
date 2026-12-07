"""Verify discarded failed capture attempts in the exact-byte bundle."""
from hashlib import sha256
import json
from pathlib import Path
import sys

parent=Path(sys.argv[1])
root=parent/"first_invalid"
if root.exists():
    initial=json.loads((root/"INDEX.json").read_bytes())
    effective={r["partition"]:r for r in json.loads((parent/"INDEX.json").read_bytes())}
    statuses=[]
    for r in initial:
        if r["status"]!="invalid":
            assert r==effective[r["partition"]]
            continue
        part=r["partition"]
        assert r["url"]==effective[part]["url"]==(root/(part+".url")).read_text().strip()
        for ext in ("body","headers"):
            p=root/(part+"."+ext)
            dig=sha256(p.read_bytes()).hexdigest() if p.exists() else None
            assert dig==r[ext+"_sha256"]
        statuses.append([part,effective[part]["status"]])
else:
    statuses=[]
print(json.dumps({"exact_retries":statuses,"initial_attempt_bytes_verified":True},sort_keys=True))
