"""Exact additive scoring for the locked route confirmation-budget study."""
from fractions import Fraction as F
from itertools import combinations
import json

PRIOR = tuple(map(F, (".95", ".72", ".53", ".37", ".18", ".08")))
GOOD, BAD = F(".9"), F(".65")
REGIMES = {"nominal": (PRIOR, GOOD), "degraded_check": (PRIOR, BAD),
           "overconfident_notices": (tuple(map(F, (".80", ".57", ".38", ".22", ".03", ".00"))), GOOD)}
ARMS = ("no_check", "random", "oldest", "expected_value")

def dispatch(p, signal):
    if signal is None:
        return p > F(3,4)
    a, b = (GOOD, 1-GOOD) if signal else (1-GOOD, GOOD)
    odds_mass_true, odds_mass_false = p*a, (1-p)*b
    return odds_mass_true > 3*odds_mass_false

def counts(i, checked, true_p, quality):
    p, t = PRIOR[i], true_p[i]
    if not checked:
        return (1-t, F(0)) if dispatch(p, None) else (F(0), t)
    d0, d1 = dispatch(p, False), dispatch(p, True)
    return ((1-t)*(quality*d0+(1-quality)*d1),
            t*((1-quality)*(not d0)+quality*(not d1)))

def gain(i):
    a,b=counts(i,False,PRIOR,GOOD)
    c,d=counts(i,True,PRIOR,GOOD)
    return 3*(a-c)+b-d

def mix(triple, arm):
    if arm=="no_check":return [(None,F(1))]
    if arm=="random":return [(i,F(1,3)) for i in triple]
    if arm=="oldest":return [(max(triple),F(1))]
    return [(max(triple,key=lambda i:(gain(i),-i)),F(1))]

def main():
    ledger=[]
    summary={}
    for regime,(truth,quality) in REGIMES.items():
        summary[regime]={}
        for arm in ARMS:
            rows=[]
            for triple in combinations(range(6),3):
                weights=mix(triple,arm)
                contributions=[(weight,counts(i,i==check,truth,quality)) for check,weight in weights for i in triple]
                a,b=[sum(weight*row[j] for weight,row in contributions) for j in range(2)]
                row={"regime":regime,"arm":arm,"triple":list(triple),"false":str(a),"missed":str(b),"loss":str(3*a+b),
                       "checks":str(sum(w for i,w in weights if i is not None)),
                       "selection":[[i,str(w)] for i,w in weights]}
                rows.append(row)
            summary[regime][arm]={k:str(sum(F(row[k]) for row in rows)/len(rows)) for k in ("false","missed","loss","checks")}
            ledger.extend(rows)
    print(json.dumps({"ledger":ledger,"summary":summary},indent=2,sort_keys=True))

if __name__=="__main__":main()
