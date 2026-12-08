"""Build the separately versioned manuscript from the last sealed source."""
from hashlib import sha256
from pathlib import Path
import re
import sys

BASE = "86fc4c8779623fa198d3afd4e2e949a283997afd8dce25d45c8ba9403a87f56d"
OLD = "Decision-unit and admission revision, 3 December 2026 (manuscript source; not formal submission)"
NEW = "Evidence thresholds revision, 8 December 2026 (manuscript source; not formal submission)"

def main(parent, insertions, target):
    b=parent.read_bytes()
    if sha256(b).hexdigest()!=BASE:
        raise ValueError("Last sealed manuscript source did not match")
    source=b.decode("utf-8")
    if source.count(OLD)!=1:
        raise ValueError("Cover edition identifier not unique")
    lines=source.replace(OLD,NEW,1).splitlines(keepends=True)
    parts=re.split(r"(?m)^@@ ([^\n]+)\n",insertions.read_text(encoding="utf-8"))
    if len(parts)!=13 or parts[0]:
        raise ValueError("Unexpected source insertion roster")
    insert={}
    for anchor,body in zip(parts[1::2],parts[2::2]):
        hit=[i for i,line in enumerate(lines) if line.startswith(anchor)]
        if len(hit)!=1 or hit[0] in insert or not body.strip():
            raise ValueError("Insertion anchor not unique: "+anchor)
        insert[hit[0]]=body.strip()+("\n" if anchor.startswith("- **L1.") else "\n\n")
    with target.open("xb") as f:
        f.write("".join(insert.get(i,"")+line for i,line in enumerate(lines)).encode("utf-8"))

if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
