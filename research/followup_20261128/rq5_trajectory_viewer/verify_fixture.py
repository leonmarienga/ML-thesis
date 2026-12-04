"""Independent arithmetic for the visible synthetic fork, without importing app or scorer code."""
import json
from fractions import Fraction as F
from pathlib import Path

f=json.loads(Path("FIXTURE.json").read_text())
scenes=f["scenarios"]
expected={"baseline":(2,2),"hold":(0,0),"spread":(1,1),"empty":(4,2)}
assert set(scenes)==set(expected)
stock_end=[]
for name,(x,y) in expected.items():
    paths=scenes[name]["events"]
    for other in ("unaided","independent_ai"):
        assert paths[other]==scenes["baseline"]["events"][other]
    red,blue,green=paths["hybrid"]
    assert red["shipment"]==[[x,y]] and red["feasible"]
    assert red["stock_before"]==[6] and red["stock_after"]==[6-x-y]
    assert F(*red["primary"])==min(F(x,4),F(y,8))
    assert F(*red["weighted_delivered"])==F(x)+F(y,2)
    assert blue["stock_before"]==green["stock_before"]==green["stock_after"]==[6-x-y]
    assert blue["reasons"]==(["stock","route"] if name=="empty" else ["route"])
    assert blue["primary"]==[0,1] and blue["feasible"] is False
    assert green["primary"] is None and green["feasible"] is None
    stock_end.append(green["stock_after"][0])
assert stock_end==[2,6,4,0]
assert scenes["baseline"]["events"]["unaided"][1]["weighted_delivered"]==[1,1]
assert scenes["baseline"]["events"]["unaided"][1]["primary"]==[0,1]
print("Four exact hybrid paths; comparator trajectories unchanged; missing, invalid and feasible zero preserved.")
