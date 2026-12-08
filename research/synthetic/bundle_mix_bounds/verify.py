# Separate generating functions, deficit score and tie/witness checks.
import json,itertools,hashlib
from pathlib import Path
from collections import Counter
ref=json.loads(Path("RESULTS.json").read_text())
all_p=[]
for a in itertools.product(range(5),repeat=3):
 if sum(a)>6: continue
 for b in itertools.product(*(range(5-n) for n in a)):
  if sum(b)<=6: all_p.append(tuple(zip(a,b)))
all_p.sort()
X=[(i,j,6-i-j) for i in range(5) for j in range(5) if 0<=6-i-j<=4]
def residual(p,x):
    return tuple(4-max(q-a,0)-max((4-q)-b,0) for (a,b),q in zip(p,x))
def result(p,worlds):
    a,m=13,5
    for x in worlds:
        ys=residual(p,x)
        a=min(a,sum(ys))
        m=min(m,*ys)
    return a,m
assert len(all_p)==len(set(all_p))==ref["plans"]
assert len(X)==ref["scenarios"]
ledger=[(p,x,residual(p,x)) for p in all_p for x in X]
assert len(ledger)==ref["ledger_rows"]
assert hashlib.sha256(json.dumps(ledger,separators=(",",":")).encode()).hexdigest()==ref["ledger_sha256"]
ties_checked=0
for k,o in ref["summary"].items():
    worlds=X if k=="aggregate" else [x for x in X if x[0]==int(k[-1])]
    assert len(worlds)==o["worlds"]
    scores={p:result(p,worlds) for p in all_p}
    assert scores[((2,2),)*3]==(o["useful_balanced"]["total"],o["useful_balanced"]["min_zone"])
    for i,name in enumerate(("total","min_zone")):
        info=o["exact"][name]
        t=info["guarantee_units"]
        assert sum(s[i]>t for s in scores.values())==0
        got={tuple(map(tuple,r["plan"])) for r in info["ties"]}
        assert got=={p for p,s in scores.items() if s[i]==t} and got
        for r in info["ties"]:
            p=tuple(map(tuple,r["plan"]))
            witness=tuple(r["witness"])
            assert witness in worlds
            s=residual(p,witness)
            assert list(s)==r["witness_service"] and (sum(s),min(s))[i]==t
            assert scores[p][1-i]==r["other"]
            ties_checked+=1
x=(0,2,4)
assert residual(((0,4),(2,2),(4,0)),x)==(4,4,4)
assert residual(((4,0),(2,2),(0,4)),x)==(0,4,0)
print(json.dumps(dict(checked_worlds=len(X),plans=len(all_p),exact_ledger=len(ledger),optimal_witnesses=ties_checked,matched_total_nonfungible=True),sort_keys=True))
