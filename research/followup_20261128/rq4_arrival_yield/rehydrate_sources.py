"""Restore pinned source blobs from an already authorized Git checkout."""
import argparse, hashlib, json, subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("repo",type=Path)
a=p.parse_args()
manifest=json.loads((here/"sources/MANIFEST.json").read_text())
for e in manifest:
    b=subprocess.check_output(["git","-C",str(a.repo),"show",f"{e['ref']}:{e['path']}"])
    oid=hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
    assert oid==e["sha"],e["path"]
    dest=here/"sources"/e["filename"]
    if dest.exists(): assert dest.read_bytes()==b,dest
    else: dest.write_bytes(b)
print(f"{len(manifest)} pinned source blobs verified/restored")
