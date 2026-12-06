"""Independent constructive integer oracle; does not import the scorer or rollout."""
import json
import sys
from fractions import Fraction

with open(sys.argv[1]) as f:
    d=json.load(f)

def points(stock, kind):
    # Scale: one dispatched unit delivers 2 half-units in A and 1 or 2 in B.
    # Four half-units = four quarters of either zone's requirement.
    multiplier = 1 if kind=="half" else 2
    cap = 0 if kind=="closed" else (4 // multiplier)
    for x in range(min(2,stock)+1):
        for y in range(min(cap,stock-x,4-x)+1):
            yield (x,y,min(2*x,multiplier*y),2*x+multiplier*y,stock-x-y)

def rank(seq):
    return (-sum(a[2] for a in seq),-sum(a[3] for a in seq),sum(a[0]+a[1] for a in seq),
        tuple(a[i] for a in seq for i in [0,1]))

def trans(seq):
    return [[[x,y],str(Fraction(w,4)),str(Fraction(t,2)),s] for x,y,w,t,s in seq]

assert len(d["rows"])==36
assert {tuple(r[:3]) for r in d["rows"]}=={
    (s,i,j) for s in range(3,7) for i in ("open","half","closed") for j in ("open","half","closed")}
for stock,i,j,m,o,gap in d["rows"]:
    A=list(points(stock,i))
    move=min(A,key=lambda a:rank([a]))
    n=move[-1]
    move2=min(points(n,j),key=lambda a:rank([a]))
    whole=min([(a,b) for a in A for b in points(a[-1],j)],key=rank)
    assert m==trans([move,move2]) and o==trans(whole)
    assert gap==str(Fraction(whole[0][2]+whole[1][2]-move[2]-move2[2],4))

s=d["separation"]
assert s["initial"]==5 and s["kinds"]==["half","open"]
assert s["unaided"]==[[[1,1],"1/4","3/2",3],[[1,2],"1/2","3",0]]
assert s["hybrid_draft"]==[1,2] and s["hybrid_changed_draft"]==[0,2]
assert s["hybrid"]==[[[2,2],"1/2","3",1],[[1,1],"infeasible",None,1]]
assert s["hybrid_changed"]==[[[1,0],"0","1",4],[[1,1],"1/2","2",2]]
assert s["independent_ai"]==next(r[3] for r in d["rows"] if r[:3]==[5,"half","open"])
print("Independent constructive feasible intervals verified 36 myopic paths, 36 clairvoyant paths and the scripted stock isolation witness.")
