"""Independent one-commodity oracle; does not import production planner or scorer."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

cards=json.loads(Path("cards.json").read_text())
found=json.loads(Path("RESULTS.json").read_text())["runs"]
variants={"accept_all":[True]*3,"override_and_missing":[[1,2],[1,0],None],
          "infeasible_first":[[6,0],True,[1,1]]}
modes=("human_only","ai_only","hybrid")
tiers=("lower","point","upper")

def valid(q,c,s):
    a,b=q
    return (0<=a<=min(c["need"][0],c["route"][0]) and
            0<=b<=min(c["need"][1],c["route"][1]) and a+b<=min(s,c["handling"]))

def metrics(c,q,tier):
    delivered=[F(x*y,10000) for x,y in zip(q,c[tier],strict=True)]
    return min(delivered[i]/c["need"][i] for i in (0,1)),sum(delivered)

def choose(c,s):
    candidates=([a,b] for a in range(s+1) for b in range(s-a+1) if valid([a,b],c,s))
    return max(candidates,key=lambda q:(*metrics(c,q,"point"),-sum(q),-q[0],-q[1]))

def rational(x):
    return [x.numerator,x.denominator]

total=0
baseline=None
for var,directives in variants.items():
    x=found[var]
    for arm in modes:
        stock=8
        for i,c in enumerate(cards):
            before=stock
            suggested=choose(c,stock) if arm!="human_only" else None
            if arm=="human_only": request=([2,2],[2,0],[1,1])[i]
            elif arm=="ai_only" or directives[i] is True: request=suggested
            else: request=directives[i]
            if request is None:
                kind="missing"
            elif valid(request,c,stock):
                kind="dispatched"
                stock-=sum(request)
            else:
                kind="infeasible"
            row=x["plans"][arm][i]
            assert row==dict(packet=c["name"],before=before,after=stock,requested=request,status=kind,
                             review_advice=suggested if arm=="hybrid" else None)
            for path in product(tiers,repeat=3):
                value=x["scores"]["/".join(path)][arm][i]
                if kind=="dispatched":
                    expected=[rational(y) for y in metrics(c,request,path[i])]
                else:
                    expected=[None,None] if kind=="missing" else [[0,1],None]
                assert value==expected
                total+=1
    others=[x["plans"][a] for a in modes[:2]]
    if baseline is None:
        baseline=others
    else:
        assert others==baseline
    if var=="accept_all":
        assert x["plans"]["hybrid"]==[
            {**row,"review_advice":row["requested"]} for row in x["plans"]["ai_only"]]
        assert all(arm["hybrid"]==arm["ai_only"] for arm in x["scores"].values())
    print(var, "terminal stock", [x["plans"][a][-1]["after"] for a in modes],
          "all-point primary", [[step[0] for step in x["scores"]["point/point/point"][a]] for a in modes])
assert total==729
print("Verified 27 frozen plan decisions and 729 realized score cells; isolated comparators.")
