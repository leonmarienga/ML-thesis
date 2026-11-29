import itertools
import json
from fractions import Fraction as F
from ledger import Event, Ledger, Scenario, score

C = Scenario((4,3,2),(4,3,0),6,(4,2,0),"fixture-v1")
A = Event("d","initial",(4,2,0))
R = Event("r","reveal",(4,2,0),"fixture-v1")

def rejected(l,e):
    snapshot = (l.initial,l.final,l.result,l.response,l.revealed,l.terminal,tuple(l.records.items()))
    try:
        l.record(e)
    except ValueError:
        assert snapshot == (l.initial,l.final,l.result,l.response,l.revealed,l.terminal,tuple(l.records.items()))
        return
    raise AssertionError(("unexpected success",e))


def main():
    tested = 0
    for action, plan in (("accept",(4,2,0)),("reject",(4,2,0)),("edit",(3,2,0))):
        end = Event("f",action,plan)
        complete = 0
        for seq in itertools.permutations((A,R,end)):
            l = Ledger(C,"assisted")
            for e in seq:
                try:
                    l.record(e)
                except ValueError:
                    pass
            if l.terminal:
                complete += 1
                assert seq == (A,R,end)
                assert l.response == action and l.final == plan and l.result == (F(0),None)
                assert l.record(end) == "retry"
                rejected(l,Event("f",action,(1,1,0)))
                rejected(l,Event("new",action,plan))
            tested += 1
        assert complete == 1
    l = Ledger(C,"assisted")
    rejected(l,R)
    l.record(A)
    rejected(l,Event("r","reveal",C.recommendation,"stale"))
    rejected(l,Event("r","reveal",(3,2,0),C.version))
    l.record(R)
    for act,plan in (("accept",(3,2,0)),("reject",(3,2,0)),("edit",(4,2,0)),("submit",(4,2,0))):
        rejected(l,Event("f",act,plan))
    for stage in ((),(A,),(A,R)):
        for action in ("timeout","withdrawal"):
            l=Ledger(C,"assisted")
            for e in stage: l.record(e)
            rejected(l,Event("stop",action,(2,2,0)))
            l.record(Event("stop",action))
            assert l.result is None and l.final is None and l.response==action
            rejected(l,Event("f","accept",C.recommendation))
    l=Ledger(C,"unaided")
    rejected(l,A); rejected(l,R)
    rejected(l,Event("f","submit",(True,1,0)))
    l.record(Event("f","submit",(3,2,1)))
    assert l.result == (F(0),"route") and l.final==(3,2,1)
    assert score(C,(4,3,0)) == (F(0),"stock")
    assert score(C,(-1,2,0)) == (F(0),"invalid_quantity")
    assert score(Scenario((4,3,2),(4,3,2),7,(2,2,2),"tmp"),(2,2,2)) == (F(1,2),None)
    print(json.dumps({"status":"synthetic instrument reference only","participants":0,"order_traces":tested,
                      "terminal_non_submission_cases":6,"checks":["commit before reveal","same-vector accept and reject remain different actions","exact retry and conflicting retry","closed zone retained","infeasible final retained","missing or withdrawn final remains unscored"]},sort_keys=True,indent=2))


if __name__=="__main__":
    main()
