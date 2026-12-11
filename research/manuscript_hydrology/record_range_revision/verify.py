"""Independent Pandoc structure proof; does not import the source builder."""
import json
from pathlib import Path
from csv import DictReader
from difflib import SequenceMatcher
import sys

old,new=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
B=old["blocks"]; C=new["blocks"]
def serial(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False)
n = [i for i,b in enumerate(B) if b["t"]=="BulletList" and '"T32."' in serial(b)]
m = [i for i,b in enumerate(C) if b["t"]=="BulletList" and '"T33."' in serial(b)]
assert len(n)==len(m)==1
assert C[m[0]]["c"][:-1]==B[n[0]]["c"]
D=C.copy()
D[m[0]]=B[n[0]]
sm=SequenceMatcher(None,[serial(x) for x in B],[serial(x) for x in D],autojunk=False)
assert all(t in ("equal","insert") for t,*_ in sm.get_opcodes())
assert sum(b-a for t,a,b,c,d in sm.get_opcodes() if t=="equal")==len(B)
def walk(x,t):
    if isinstance(x,dict):
        if x.get("t")==t:yield x
        for v in x.values():yield from walk(v,t)
    if isinstance(x,list):
        for v in x:yield from walk(v,t)
ai=list(walk(old,"Image"));bi=list(walk(new,"Image"))
assert ai==bi and len(ai)==11
ah=[h for h in walk(old,"Header") if h["c"][0]==2 and '"Chapter"' in serial(h)]
bh=[h for h in walk(new,"Header") if h["c"][0]==2 and '"Chapter"' in serial(h)]
assert len(ah)==6 and ah==bh
at=list(walk(old,"Table")); bt=list(walk(new,"Table"))
ap=list(walk(old,"Math")); bp=list(walk(new,"Math"))
assert len(bt)==len(at)+1 and len(bp)==len(ap)+4
t33=[t for t in bt if '"T33."' in serial(t)]
assert len(t33)==1
with Path(__file__).with_name("EVIDENCE.tsv").open() as f:
    expected={f'https://github.com/leonmarienga/ML-thesis/blob/{r["commit"]}/{r["path"]}' for r in DictReader(f,delimiter="\t")}
found={x["c"][2][0] for x in walk(t33,"Link")}
assert len(expected)==5 and expected==found, (expected,found)
anchors={h["c"][1][0] for h in walk(new,"Header")}
assert len(anchors)==len(list(walk(new,"Header")))
for pre in ("separate-record-identity","evidence-keys-resumable","an-apparent-match","preserve-a-verified-evidence-chain"):
    assert any(x.startswith(pre) for x in anchors),pre
assert old["meta"]==new["meta"]
print(f"{len(B)-1} unchanged blocks and one appended table-index item")
print(f"{len(B)} to {len(C)} total blocks; 6 chapters and 11 exact figure objects")
print(f"{len(at)} to {len(bt)} tables; {len(ap)} to {len(bp)} math nodes")
print("Five pinned table links, four new unique headings, unchanged metadata")
