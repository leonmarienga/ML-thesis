"""Independent algorithmic AI-only comparator on tiny fictional case packets."""
import hashlib
import importlib.util
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

def load_scorer(p):
    if hashlib.sha256(p.read_bytes()).hexdigest() != "e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f":
        raise ValueError("unapproved scorer bytes")
    spec = importlib.util.spec_from_file_location("score_dispatch", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod

S = load_scorer(Path(sys.argv[1]))
WORLDS = ("open", "half", "closed")

def case(kind, stock):
    return S.Case.from_dict(dict(need=[[2,2]], stock=[stock], route=[4,0 if kind=="closed" else 4],
        handling=4, cargo=[1], volume=[1], weight=[1], arrival_bp=[[10000,5000 if kind=="half" else 10000]]))

def score_plan(c, plan):
    r = S.score(c, dict(state="submitted", shipments=[list(plan)]))
    if r["feasible"]:
        return (plan, F(*r["primary"]), F(*r["weighted_delivered"]), c.stock[0]-sum(plan))
    return None

def feasible(c):
    for plan in itertools.product(range(c.stock[0]+1), repeat=2):
        r = score_plan(c, plan)
        if r is not None:
            yield r

def objective(actions):
    return (sum(r[1] for r in actions), sum(r[2] for r in actions),
        -sum(sum(r[0]) for r in actions), tuple(-a for r in actions for a in r[0]))

def select(current):
    return max(feasible(current), key=lambda r: objective((r,)))

def ai_rollout(kinds, stock):
    ledger = []
    for kind in kinds:
        r = select(case(kind, stock))
        ledger.append(r)
        stock = r[-1]
    return tuple(ledger)

def upper_bound(first, second, stock):
    return max(((x,y) for x in feasible(case(first, stock)) for y in feasible(case(second,x[-1]))),key=objective)

def encode(steps):
    return [[list(r[0]),str(r[1]),str(r[2]),r[3]] for r in steps]

def scripted(kinds, finals, stock):
    out=[]
    for k,plan in zip(kinds, finals, strict=True):
        r=score_plan(case(k, stock), plan)
        if r is None:
            out.append([list(plan),"infeasible",None,stock])
        else:
            out += encode((r,))
            stock=r[-1]
    return out

def run():
    rows=[]
    for stock, early, late in itertools.product(range(3,7), WORLDS, WORLDS):
        causal=ai_rollout((early,late),stock)
        full=upper_bound(early,late,stock)
        gap=objective(full)[0]-objective(causal)[0]
        assert gap >= 0
        rows.append([stock,early,late,encode(causal),encode(full),str(gap)])
    groups={(row[0],row[1]) for row in rows}
    for stock,early in groups:
        assert len({json.dumps(r[3][0]) for r in rows if r[:2]==[stock,early]})==1
    kinds=("half","open")
    independent=encode(ai_rollout(kinds,5))
    h1=scripted(kinds,((2,2),(1,1)),5)
    h2=scripted(kinds,((1,0),(1,1)),5)
    assert h1!=h2 and independent==encode(ai_rollout(kinds,5))
    return dict(schema="fixture-v1", columns=["initial_stock","first","second","causal","bound","minimum_service_gap"],
        step_columns=["plan","minimum_service","weighted_delivered","stock_after"],rows=rows,
        separation=dict(kinds=kinds,initial=5,unaided=scripted(kinds,((1,1),(1,2)),5),hybrid_draft=[1,2],hybrid=h1,hybrid_changed_draft=[0,2],hybrid_changed=h2,independent_ai=independent))

if __name__=="__main__":
    print(json.dumps(run(), sort_keys=True, separators=(",",":")))
