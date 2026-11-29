"""Fabricated lot fixture: different arrival, eligibility and knowledge clocks."""
from dataclasses import dataclass
import json

@dataclass(frozen=True)
class Lot:
    key: str
    sent: int
    target: str
    arrived: int | None = None
    location: str | None = None
    receipt_known: int | None = None
    use_by: int | None = None
    approved_qty: int | None = None
    verified_known: int | None = None

def evaluate(lots, horizon, snapshot):
    if len(set(x.key for x in lots)) != len(lots):
        raise ValueError("duplicate lot identity")
    if snapshot < horizon:
        raise ValueError("snapshot predates evaluation horizon")
    sent=physical=eligible=physical_known=verified=unconfirmed_usable=0
    for x in lots:
        if not 0 < x.sent or (x.approved_qty is not None and not 0 <= x.approved_qty <= x.sent):
            raise ValueError("invalid quantity")
        sent+=x.sent
        if x.arrived is None:
            continue
        if (x.receipt_known is not None and x.receipt_known<x.arrived) or (x.verified_known is not None and x.verified_known<x.arrived):
            raise ValueError("receipt before physical arrival")
        if x.arrived > horizon or x.location != x.target:
            continue
        physical+=x.sent
        if x.receipt_known is not None and x.receipt_known<=snapshot:
            physical_known+=x.sent
        if x.use_by is None or x.arrived>x.use_by:
            continue
        if x.approved_qty is None:
            continue
        eligible+=x.approved_qty
        if x.verified_known is not None and x.verified_known<=snapshot:
            verified+=x.approved_qty
        else:
            unconfirmed_usable+=x.approved_qty
    return dict(dispatch=sent,physical_arrived_retrospective=physical,
                physically_reported_as_of=physical_known,usable_arrived_retrospective=eligible,
                usable_verified_as_of=verified,usable_arrived_but_not_yet_verified=unconfirmed_usable)

A=(Lot("a1",20,"hub",2,"hub",2,4,20,3), Lot("a2",10,"hub",3,"hub",3,4,10,5),
   Lot("a3",60,"hub",4,"hub",4,3,0,5), Lot("a4",10,"hub"))
B=(Lot("b1",50,"hub",2,"hub",2,4,50,4), Lot("b2",30,"hub",4,"hub",4,4,30,6),
   Lot("b3",20,"hub",3,"alternate",3,4,20,3))
def main():
    a,b=evaluate(A,4,4),evaluate(B,4,4)
    assert (a["physical_arrived_retrospective"],b["physical_arrived_retrospective"])==(90,80)
    assert (a["usable_arrived_retrospective"],b["usable_arrived_retrospective"])==(30,80)
    assert (a["usable_verified_as_of"],b["usable_verified_as_of"])==(20,50)
    assert (a["usable_arrived_but_not_yet_verified"],b["usable_arrived_but_not_yet_verified"])==(10,30)
    assert (evaluate(A,4,6)["usable_verified_as_of"],evaluate(B,4,6)["usable_verified_as_of"])==(30,80)
    assert evaluate(B,3,6)["usable_verified_as_of"]==50
    try: evaluate(A+A[:1],4,4)
    except ValueError: pass
    else: raise AssertionError("duplicate accepted")
    print(json.dumps({"fixture_only":True,"horizon":4,"day4":{"A":a,"B":b},
                      "day6_snapshot_same_horizon":{"A":evaluate(A,4,6),"B":evaluate(B,4,6)}},indent=2,sort_keys=True))
if __name__=="__main__": main()
