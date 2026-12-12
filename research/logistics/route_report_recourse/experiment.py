"""Record the complete synthetic scenario × rule ledger. Python 3.10+."""
import itertools
import json

TRAVEL = {'DA':3,'AB':2,'BD':5,'AC':4,'CD':6,'AD':3,'DB':5}
NEED, DEAD = dict(A=2,B=4,C=4), dict(A=9,B=14,C=16)
REPORTS = [('none',None,None),('closed',3,3),('closed',4,4),('closed',3,5),('open',4,4)]
RULES = ('direct','detour','receipt','issue_diagnostic')

def run(ab, detour, da, report, rule):
    message, issue, receipt = report
    cutoff = 4 + da
    visible = receipt is not None and receipt <= cutoff
    divert = (rule == 'detour' or
              (message == 'closed' and ((rule == 'receipt' and visible) or
                  (rule == 'issue_diagnostic' and issue <= cutoff))))
    delivered = dict(A=0,B=0,C=0)
    late = delivered.copy()
    statuses, drive, ledger = [],0,[]
    for path in (('A','D','B','D') if divert else ('A','B','D'), ('A','C','D')):
        origin, now = 'D', 0
        attempted = []
        for i,dest in enumerate(path):
            edge = origin+dest
            blocked = now >= 4 and ((edge == 'AB' and ab) or (edge == 'AD' and detour == 'AD_blocked'))
            if blocked:
                attempted.append([edge,now,None,None,0,0])
                statuses.append('interrupted')
                break
            length = TRAVEL[edge] + (da if edge == 'DA' else 1 if edge == 'DB' and detour == 'DB_plus1' else 0)
            arrival = now + length
            drive += length
            done = arrival + int(i < len(path)-1)
            on = off = 0
            if dest != 'D':
                cargo = 1 if dest == 'A' else 3
                if done <= DEAD[dest]:
                    on = cargo
                    delivered[dest] += cargo
                else:
                    off = cargo
                    late[dest] += cargo
            attempted.append([edge,now,arrival,done,on,off])
            origin,now = dest,done
        else:
            statuses.append('returned' if now <= 20 else 'late_return')
        ledger.append(attempted)
    return dict(ab_blocked=ab,detour=detour,da_plus=da,report=report,cutoff=cutoff,
                visible=visible,rule=rule,route='detour' if divert else 'direct',
                delivered=list(delivered.values()),late=list(late.values()),
                total=sum(delivered.values()),min4=min(delivered[z]*4//NEED[z] for z in NEED),
                drive=drive,status=statuses,legs=ledger)

if __name__ == '__main__':
    rows = [run(*inputs) for inputs in itertools.product(
        (False,True),('nominal','DB_plus1','AD_blocked'),(0,1),REPORTS,RULES)]
    print(json.dumps(rows,separators=(',',':')))
