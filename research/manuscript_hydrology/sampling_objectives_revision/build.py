"""Apply only the pinned chapter insertions; make no replacements."""
from hashlib import sha256
from pathlib import Path
import sys

parent,out,insert=map(Path,sys.argv[1:])
raw=parent.read_bytes()
assert sha256(raw).hexdigest()=="46f2a8c8040907d6eadbe6f58f2e3a4e7ce1ba017b094b4f84fce6a30904c056"
text=raw.decode("utf-8")
sections=insert.read_text(encoding="utf-8").strip().split("@@ ")[1:]
assert len(sections)==7
for section in sections:
    anchor,body=section.split("\n",1)
    body=body.strip()
    hits=[i for i,l in enumerate(text.splitlines()) if l.startswith(anchor)]
    assert len(hits)==1,(anchor,hits)
    lines=text.splitlines(keepends=True)
    lines.insert(hits[0],body+"\n\n")
    text="".join(lines)
with out.open("xb") as dst:
    dst.write(text.encode("utf-8"))
