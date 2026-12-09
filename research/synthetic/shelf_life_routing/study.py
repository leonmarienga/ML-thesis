import itertools as it
import json

ROSTERS = ((2,2,5,5),(2,3,4,6),(3,4,5,6),(2,3,5))

def plans(n):
    return [x for x in it.product("FNH",repeat=n) if x.count("N")<=2 and x.count("F")<=2]

def score(lots, x, far, margin):
    n=f=0
    for life,z in zip(lots,x):
        if z == "N" and 1+margin <= life: n+=1
        if z == "F" and far+margin <= life: f+=1
    return [n,f]

def run():
    for lots, nominal, delay, margin, p4 in it.product(ROSTERS,(2,3),(1,2),(0,1),(1,3)):
        states=(nominal,nominal+delay,nominal+delay+2)
        cand=plans(len(lots))
        scores={x:[score(lots,x,s,margin) for s in states] for x in cand}
        def measures(x):
            normal, late, stress=scores[x]
            ev=(4-p4)*sum(normal)+p4*sum(late)
            worst=min(*normal,*late)
            return sum(normal),min(normal),ev,worst,-(len(x)-x.count("H"))
        def best(order):
            return max(cand,key=lambda x:tuple(measures(x)[i] for i in order))
        n=len(lots)
        choices={
            "expiry_far_first":tuple("FF"+"N"*(n-2)),
            "expiry_near_first":tuple("NN"+"F"*(n-2)),
            "nominal":best((0,1,4)),
            "expected":best((2,4)),
            "worst_zone":best((3,2,4)),
        }
        yield {"expiry":lots,"far_nominal":nominal,"delay":delay,"margin":margin,"p4":p4,
               "feasible":len(cand),"policies":{k:{"plan":"".join(x),"scores":scores[x],
                  "metrics":measures(x)} for k,x in choices.items()}}

if __name__=="__main__":
    for row in run(): print(json.dumps(row,sort_keys=True,separators=(",",":")))
