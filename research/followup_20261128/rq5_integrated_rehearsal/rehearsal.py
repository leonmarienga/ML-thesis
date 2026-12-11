"""Integrate approved fictional inputs for an offline, independent-arm rehearsal."""
from hashlib import sha256
from itertools import product
import importlib
import json
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
PINS = {
    "cards.json":"0e3f4ad7e2726c51f4e86a36f3fe1f2d7e4d0d9f802cd1aabba52cbe2f88a738",
    "policy.py":"9a817deface1f3124ed55e2e9b3df2cc1a133dd0c60d8bb57fb2a0403e82a7bc",
    "score_dispatch.py":"e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f",
}
NAMES=("human_only","ai_only","hybrid")
HUMAN=((2,2),(2,0),(1,1))
VARIANTS={"accept_all":("accept",)*3,
          "override_and_missing":((1,2),(1,0),None),
          "infeasible_first":((6,0),"accept",(1,1))}
TIERS=("lower","point","upper")

def main():
    for name,digest in PINS.items():
        if sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise ValueError("Unpinned source: "+name)
    p=importlib.import_module("policy")
    cards=json.loads((ROOT/"cards.json").read_text())
    runs={}
    for key,directives in VARIANTS.items():
        plans={}
        for arm in NAMES:
            stock=8
            out=[]
            for i,card in enumerate(cards):
                step={"packet":card["name"],"before":stock,"review_advice":None}
                if arm=="ai_only":
                    q=p.choose(card,stock,"point")
                elif arm=="human_only":
                    q=HUMAN[i]
                else:
                    suggestion=p.choose(card,stock,"point")
                    step["review_advice"]=suggestion
                    q=suggestion if directives[i]=="accept" else directives[i]
                if q is None:
                    state="missing"
                else:
                    feasible=p.score(p.case(card,stock,card["upper"]),p.submitted(q))["feasible"]
                    state="dispatched" if feasible else "infeasible"
                    if feasible:
                        stock-=sum(q)
                step.update(requested=q,status=state,after=stock)
                out.append(step)
            plans[arm]=out
        runs[key]={"plans":plans,"scores":{}}
    # Evaluation phase: no feedback into any selection or inventory.
    for path in product(TIERS,repeat=3):
        for run in runs.values():
            for arm,trace in run["plans"].items():
                point=[]
                for card,tier,row in zip(cards,path,trace,strict=True):
                    state=row["status"]
                    if state=="dispatched":
                        hit=p.score(p.case(card,row["before"],card[tier]),p.submitted(row["requested"]))
                        if not hit["feasible"]:
                            raise ValueError("Upper-guarded plan failed on in-band realization")
                        point.append([hit["primary"],hit["weighted_delivered"]])
                    elif state=="missing":
                        point.append([None,None])
                    else:
                        point.append([[0,1],None])
                run["scores"].setdefault("/".join(path),{})[arm]=point
    print(json.dumps({"scope":"fictional_only","pins":PINS,"runs":runs},sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main()
