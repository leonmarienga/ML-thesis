"""Independent source preservation and structure proof using Pandoc's parsed blocks."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

old,new,ins=map(Path,sys.argv[1:])
raw0=old.read_bytes()
raw1=new.read_bytes()
p=[bytes(q.strip(),"utf-8") for q in re.split(r"(?m)^@@ [^\n]+\n",ins.read_text(encoding="utf-8")) if q.strip()]
reverted=raw1
for addition in p:
    token=addition+b"\n\n"
    assert reverted.count(token)==1
    reverted=reverted.replace(token,b"",1)
assert reverted==raw0
def ast(path):
    return json.loads(subprocess.run(["pandoc","-f","markdown","-t","json",str(path)],check=True,capture_output=True).stdout)
a,b=map(ast,(old,new))
assert a["meta"]==b["meta"]
def counter(item):
    c=Counter()
    def walk(x):
        if isinstance(x,dict):
            if x.get("t") in ("Table","Image","Math","Link","Header"):
                c[x["t"]]+=1
            for v in x.values():walk(v)
        elif isinstance(x,list):
            for v in x:walk(v)
    walk(item)
    return dict(c)
i=0
new_blocks=[]
for block in b["blocks"]:
    if i<len(a["blocks"]) and block==a["blocks"][i]:
        i+=1
    else:
        new_blocks.append(block)
assert i==len(a["blocks"]) and len(new_blocks)==9 and all(x["t"]=="Para" for x in new_blocks)
aa,bb=counter(a),counter(b)
for k in ("Table","Image","Math","Header"):
    assert aa[k]==bb[k]
assert bb["Link"]-aa["Link"]==5
for h in (b"## Chapter 1",b"## Chapter 2",b"## Chapter 3",b"## Chapter 4",b"## Chapter 5",b"## Chapter 6"):
    assert raw1.count(h)==raw0.count(h)==1
for s in (b"91.01%",b"143 reserved FY2025",b"4,308 of 4,320",b"521 native",b"36.99 ft",b"40.79 ft NAVD88",b"43/20",b"7/120",b"23/120"):
    assert s in raw1
print(json.dumps(dict(parent_sha256=sha256(raw0).hexdigest(),output_sha256=sha256(raw1).hexdigest(),
                      preserved_parent_blocks=i,new_paragraphs=len(new_blocks),original_counts=aa,final_counts=bb,
                      parent_bytes_exact_after_revert=True),sort_keys=True,indent=2))
