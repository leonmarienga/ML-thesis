"""Replay pinned reset plans against the common scorer; no participant data."""
import itertools
import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path
from score_dispatch import Case, score
from exact_comparator import exact_comparator

cases=json.loads(Path("cases.json").read_text())
assert cases["controller"]=="demo-leximin-v1" and cases["scope"]=="fictional_reset_only"
prev=json.loads(Path("results.json").read_text())
assert len(prev)==len(cases["cases"])==4
by_id={r["case"]:r for r in prev}
data=[]
for key,stock,need,route,zone_weight in cases["cases"]:
    raw=dict(need=[need],stock=[stock],route=route,handling=stock,
             cargo=[1],volume=[1],weight=[1],arrival_bp=[[10000]*len(need)])
    c=Case.from_dict(raw)
    def submit(v): return {"state":"submitted","shipments":[v]}
    def check(v):
        obj=dict(case=raw,submission=submit(v))
        answer=score(c,obj["submission"])
        cli=subprocess.run([sys.executable,"-I","score_dispatch.py"],
                           input=json.dumps(obj),text=True,capture_output=True,check=True)
        assert answer==json.loads(cli.stdout) and answer["feasible"]
        assert F(*answer["primary"])==min(F(x,d) for x,d in zip(v,need))
        assert F(*answer["weighted_delivered"])==sum(v)
        return answer
    optimum=exact_comparator(c)
    v=optimum["submission"]["shipments"][0]
    all_v=(q for q in itertools.product(*(range(min(capa,d)+1) for capa,d in zip(route,need))) if sum(q)<=stock)
    ranks=[(-min(F(x,d) for x,d in zip(q,need)),-sum(q),q) for q in all_v]
    assert tuple(v)==min(ranks)[2] and len(ranks)==optimum["feasible"]
    plans={"common_optimum":v,**{a:by_id[key][a]["plan"] for a in ("comparator","greedy")}}
    data.append({"case":key,"feasible_count":len(ranks),
                 "plans":{label:dict(alloc=q,score=check(q),
                          policy_zone_weighted_units=sum(a*w for a,w in zip(q,zone_weight)))
                          for label,q in plans.items()}})
print(json.dumps(data,sort_keys=True,indent=2))
