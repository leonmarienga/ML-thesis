import hashlib, json, re, sys
from pathlib import Path

PIN = "c980d46ca3914fd477471716e82f9164718b97a3b6d6a6b8c8d0e32d379323a0"
COMMIT = "f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5"
root = Path(__file__).resolve().parent
src, evidence, out = map(Path, sys.argv[1:])
data=src.read_bytes()
if hashlib.sha256(data).hexdigest()!=PIN:
    raise ValueError("Unexpected parent edition")
text=data.decode()
items={}
for line in (root/"EVIDENCE.tsv").read_text().splitlines():
    key, rel, sha, title=line.split("\t")
    raw=(evidence/rel).read_bytes()
    blob=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
    if blob!=sha or key in items:
        raise ValueError(f"Evidence mismatch: {rel}")
    items[key]=f"[{title}](https://github.com/leonmarienga/ML-thesis/blob/{COMMIT}/{rel})"
pieces=json.loads((root/"insertions.json").read_text())
for key in ["4","5","6","references"]:
    anchor = f"## Chapter {key} " if key!="references" else "## References\n"
    if text.count("\n"+anchor) != 1:
        raise ValueError(f"Nonunique anchor {anchor}")
    text=text.replace("\n"+anchor,"\n"+pieces[key]+anchor)
used=re.findall(r"\{\{(\w+)\}\}",pieces["appendix"])
if sorted(used)!=sorted(items):
    raise ValueError("Evidence map and appendix do not agree")
text+=re.sub(r"\{\{(\w+)\}\}",lambda m:items[m[1]],pieces["appendix"])
out.write_bytes(text.encode())
