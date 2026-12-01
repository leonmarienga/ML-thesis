"""Bounded exact zone-factorized comparator for candidate single dispatches."""
from collections import namedtuple
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import prod
from score_dispatch import SCALE, score

Option=namedtuple("Option","actions delivery coverage")
@dataclass
class Limits:
    local_grid: int = 150_000
    transitions: int = 2_000_000
    states: int = 50_000

def caps(case,j):
    for i,q in enumerate(case.stock):
        k=min(q,case.route[j]//case.cargo[i],case.handling//case.volume[i])
        a=case.arrival_bp[i][j]
        if a:
            k=min(k,SCALE*case.need[i][j]//a)
        yield k

def solve(case, limits=None):
    bounds=limits or Limits()
    if any(type(getattr(bounds,k)) is not int or getattr(bounds,k)<=0
           for k in ("local_grid","transitions","states")):
        raise ValueError("all search limits must be positive integers")
    r,m=len(case.stock),len(case.route)
    sizes=[tuple(caps(case,j)) for j in range(m)]
    local_total=sum(prod(x+1 for x in c) for c in sizes)
    if local_total>bounds.local_grid:
        raise ValueError("local grid limit exceeded; no optimum reported")
    all_options=[]
    breaks={Fraction(0)}
    for j,tops in enumerate(sizes):
        demand=SCALE*sum(w*row[j] for w,row in zip(case.weight,case.need))
        options=[]
        for a in product(*(range(k+1) for k in tops)):
            if sum(q*k for q,k in zip(a,case.cargo))>case.route[j]:
                continue
            if sum(q*k for q,k in zip(a,case.volume))>case.handling:
                continue
            d=sum(a[i]*case.arrival_bp[i][j]*case.weight[i] for i in range(r))
            cov=Fraction(d,demand) if demand else None
            if cov is not None: breaks.add(cov)
            options.append(Option(a,d,cov))
        all_options.append(options)
    transitions=peak=0
    zero=(0,)*r
    empty=((),)*r

    def admit(floor, keep_plan=False):
        nonlocal transitions,peak
        states={zero:(0,empty)}
        for opts in all_options:
            allowed=[o for o in opts if o.coverage is None or o.coverage>=floor]
            nxt={}
            for used,(val,plan) in states.items():
                for o in allowed:
                    transitions+=1
                    if transitions>bounds.transitions:
                        raise ValueError("transition limit exceeded; no optimum reported")
                    k=tuple(u+v for u,v in zip(used,o.actions))
                    if any(a>b for a,b in zip(k,case.stock)):
                        continue
                    if sum(a*b for a,b in zip(k,case.volume))>case.handling:
                        continue
                    if keep_plan:
                        candidate=(val+o.delivery,tuple(row+(q,) for row,q in zip(plan,o.actions)))
                        prev=nxt.get(k)
                        if prev is None or (-candidate[0],candidate[1])<(-prev[0],prev[1]):
                            nxt[k]=candidate
                    else:
                        nxt[k]=(0,empty)
                    if len(nxt)>bounds.states:
                        raise ValueError("state limit exceeded; no optimum reported")
            peak=max(peak,len(nxt))
            if not nxt: return None
            states=nxt
        return states

    levels=sorted(breaks)
    lo,hi=0,len(levels)
    while lo+1<hi:
        mid=(lo+hi)//2
        if admit(levels[mid]) is None: hi=mid
        else: lo=mid
    floor=levels[lo]
    states=admit(floor,True)
    if states is None: raise RuntimeError("zero plan missing")
    used,(delivery,plan)=min(states.items(),key=lambda t:(-t[1][0],sum(t[0]),t[1][1]))
    action={"state":"submitted","shipments":[list(row) for row in plan]}
    checked=score(case,action)
    if checked["feasible"] is not True or Fraction(*checked["primary"])!=floor or Fraction(*checked["weighted_delivered"])!=Fraction(delivery,SCALE):
        raise RuntimeError("candidate does not pass common scorer")
    return dict(submission=action,score=checked,local_grid_total=local_total,
                naive_grid_total=prod(prod(k+1 for k in c) for c in sizes),
                levels=len(levels),transitions=transitions,peak_states=peak)
