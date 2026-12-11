"""Inspect compiled Pandoc blocks independently of manuscript generator."""
from collections import Counter
import csv
import json
from pathlib import Path
from sys import argv

def read(path):
    return json.loads(Path(path).read_text())["blocks"]

def tree(x):
    if isinstance(x,dict):
        yield x
        yield from tree(x.get("c"))
    elif isinstance(x,list):
        for v in x:
            yield from tree(v)

A,B=map(read,argv[1:])
assert len(A)==631 and len(B)==645
expected={"3.30","4.30","5.23","6.4"}
head=lambda x: [d["c"][2][0]["c"] for d in x if d["t"]=="Header" and d["c"][2]]
assert set(head(B))-set(head(A))==expected
assert [x for x in head(B) if x=="Chapter"]==["Chapter"]*6
idx=0
revised_list=0
for v in B:
    if idx>=len(A):
        break
    p=A[idx]
    if v==p:
        idx+=1
    elif (v["t"]==p["t"]=="BulletList" and len(v["c"])==len(p["c"])+1
          and v["c"][:-1]==p["c"]):
        assert "T32." in json.dumps(v["c"][-1])
        revised_list+=1
        idx+=1
assert idx==len(A) and revised_list==1
x,y=(Counter(d["t"] for d in tree(z) if "t" in d) for z in (A,B))
assert x["Image"]==y["Image"]==11
assert y["Table"]==x["Table"]+1==43
assert x["Math"]==46 and y["Math"]==52
assert len([d for d in B if d["t"]=="Table" and "T32." in json.dumps(d)])==1
with open("EVIDENCE.tsv") as f:
    refs=[f'https://github.com/leonmarienga/ML-thesis/blob/{r["commit"]}/{r["path"]}' for r in csv.DictReader(f,delimiter="\t")]
links=[d["c"][-1][0] for d in tree(B) if d.get("t")=="Link"]
assert len(refs)==5 and all(links.count(ref)==1 for ref in refs)
print("Six chapters; 630 unchanged inherited blocks and one 1-item table-index extension.")
print("11 preserved figures; tables 42 to 43; math nodes 46 to 52; five exact evidence links.")
