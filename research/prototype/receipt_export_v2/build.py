"""Add an immutable input contract to exports; keep the archived viewer untouched."""
from hashlib import sha256
import json
from pathlib import Path
from sys import argv

self=Path(__file__).resolve().parent
source,target=map(Path,argv[1:])
raw=source.read_bytes()
if sha256(raw).hexdigest()!="a2f3df6916a2e020f9b2e86ac683b9bbbf6ee25341bfb011106914deb5d72d62":
    raise SystemExit("Wrong pinned viewer")
text=raw.decode("utf-8")
model=json.loads((self/"MODEL.json").read_text())
model_bytes=json.dumps(model,separators=(",",":"),sort_keys=True).encode()
digest=sha256(model_bytes).hexdigest()
assert digest==(self/"MODEL_DIGEST.txt").read_text().strip()
changes={
 "byId('save').onclick=()=>{\n const i=selected(), g=groups[i];\n const result={schema:'rq4-receipt-clock-replay-v1',":
    "function exportCase(i){\n const g=groups[i];\n return {schema:'rq4-receipt-clock-replay-v2',",
 "site_order:phases,rows:g};\n const object=":
    "site_order:phases,model:"+model_bytes.decode()+",model_sha256:'"+digest+"',rows:g};\n}\n"+
    "byId('save').onclick=()=>{\n const i=selected(), result=exportCase(i);\n const object=",
 "link.download='rq4-receipt-clock-case-'":"link.download='rq4-receipt-clock-v2-case-'",
 ">Export this scenario (JSON)<":">Export replayable scenario (JSON)<"
}
for a,b in changes.items():
    if text.count(a)!=1: raise SystemExit("Missing or ambiguous export anchor")
    text=text.replace(a,b)
target.write_bytes(text.encode("utf-8"))
