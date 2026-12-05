"""Independent Pandoc AST integrity check. No image loads, rendering or external calls."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys

def load(p):
    return json.loads(subprocess.check_output(["pandoc","-f","markdown","-t","json",p]))

def tally(obj,out):
    if isinstance(obj,dict):
        if "t" in obj: out[obj["t"]]+=1
        for c in obj.values(): tally(c,out)
    elif isinstance(obj,list):
        for c in obj: tally(c,out)

p,r=sys.argv[1:3]
a,b=load(p),load(r)
assert a["meta"]==b["meta"]
i=0
for block in b["blocks"]:
    if i<len(a["blocks"]) and a["blocks"][i]==block: i+=1
assert i==len(a["blocks"]), i
counts=[Counter(),Counter()]
for x,c in zip([a,b],counts): tally(x,c)
text=Path(r).read_text()
assert sum(line.startswith("## Chapter ") for line in text.splitlines())==6
assert "### 3.19 " in text and "### 4.19 " in text and "### 5.12 " in text
assert counts[1]["Table"]==counts[0]["Table"]+1
assert counts[0]["Image"]==counts[1]["Image"]==11
assert "all reserved FY2025 outcomes remain unopened" in text
print(json.dumps({"parent_blocks":i,"revision_blocks":len(b["blocks"]),
                  "tables":counts[1]["Table"],"images":counts[1]["Image"],
                  "math":counts[1]["Math"],"sha256":hashlib.sha256(Path(r).read_bytes()).hexdigest()},
                 sort_keys=True))
