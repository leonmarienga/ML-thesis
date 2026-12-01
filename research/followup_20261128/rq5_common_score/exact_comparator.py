"""Bounded exhaustive comparator for fictional RQ5 cases, not a production optimizer."""
from fractions import Fraction
from itertools import product
from math import prod
from score_dispatch import SCALE, score

LIMIT=50_000

def exact_comparator(case, *, limit=LIMIT):
    if type(limit) is not int or not 1<=limit<=LIMIT:
        raise ValueError("invalid enumeration limit")
    n,m=len(case.stock),len(case.route)
    caps=[]
    for i,j in product(range(n),range(m)):
        top=min(case.stock[i],case.route[j]//case.cargo[i],case.handling//case.volume[i])
        if case.arrival_bp[i][j]:
            top=min(top,SCALE*case.need[i][j]//case.arrival_bp[i][j])
        caps.append(top)
    space=prod(c+1 for c in caps)
    if space>limit:
        raise ValueError("exhaustive comparator limit exceeded; no result")
    best=None
    scanned=feasible=0
    for q in product(*(range(c+1) for c in caps)):
        envelope={"state":"submitted","shipments":[list(q[i*m:(i+1)*m]) for i in range(n)]}
        outcome=score(case,envelope)
        scanned+=1
        if outcome["feasible"] is not True:
            continue
        feasible+=1
        rank=(-Fraction(*outcome["primary"]),-Fraction(*outcome["weighted_delivered"]),sum(q),q)
        if best is None or rank<best[0]:
            best=(rank,envelope,outcome)
    if best is None or scanned!=space:
        raise RuntimeError("every valid case must admit a zero plan")
    return {"submission":best[1],"score":best[2],"searched":scanned,"feasible":feasible}
