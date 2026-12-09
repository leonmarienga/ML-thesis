import itertools as it
import json

MASKS=((7,7,7,7),(3,1,2,4),(3,5,6,4),(1,3,4,6))
EXP=((2,3,5,6),(2,4,4,7),(3,3,4,5))
ROUTES=((1,2,3),(1,3,4))
DELAYS=((0,0,0),(2,0,1),(0,1,2),(2,2,3),(1,3,0))
LAWS=((2,1,1),(1,1,2))

def run():
    for masks,life,route,margin,law in it.product(MASKS,EXP,ROUTES,(0,1),LAWS):
        times=tuple(tuple(a+b+margin for a,b in zip(route,d)) for d in DELAYS)
        eligible=[tuple(i for i in range(4) if masks[i]&(1<<z) and life[i]>=times[0][z]) for z in range(3)]
        cand=[]
        for plan in it.product(*(x+(4,) for x in eligible)):
            slots=[i for i in plan if i<4]
            if len(slots)!=len(set(slots)):continue
            totals=[sum(i<4 and life[i]>=window[z] for z,i in enumerate(plan)) for window in times]
            slack=min((life[i]-window[z] for window in times[:3] for z,i in enumerate(plan) if i<4),default=-99)
            ev4=sum(a*b for a,b in zip(totals,law))
            cand.append((plan,totals,[ev4,min(totals[:3]),slack,len(slots)]))
        def greedy(order):
            picks=[4,4,4]; used=set()
            for z in order:
                if options:=(set(eligible[z])-used):
                    picks[z]=min(options,key=lambda i:(life[i],i));used.add(picks[z])
            return next(x for x in cand if x[0]==tuple(picks))
        def best(axes):
            return min(cand,key=lambda x:tuple(-x[2][i] for i in axes)+(x[2][3],x[0]))
        choices={"near":greedy(range(3)),"scarcity":greedy(sorted(range(3),key=lambda z:(len(eligible[z]),z))),
                 "mean":best((0,)),"min":best((1,0)),"slack":best((0,2))}
        yield {"masks":masks,"life":life,"route":route,"margin":margin,"law":law,
               "n":len(cand),"choices":choices}

if __name__=="__main__":
    for r in run(): print(json.dumps(r,sort_keys=True,separators=(",",":")))
