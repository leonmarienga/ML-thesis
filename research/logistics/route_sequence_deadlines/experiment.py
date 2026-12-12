"""Exhaustive two-truck plan search. Fully constructed scenarios."""
import itertools as it
import json

N=(0,2,4,4)
DEAD=(0,9,14,16)
SHIFT=20
T=((0,3,5,6),(3,0,2,4),(5,2,0,2),(6,4,2,0))
DEV={
 "nominal": ({},{}),
 "AB_delay": ({(1,2):3,(2,1):3},{}),
 "depot_AC_delay": ({(0,1):1,(0,3):1},{})
}
HELD={
 "AB_closed": ({},{(1,2):4,(2,1):4}),
 "BC_closed": ({},{(2,3):4,(3,2):4}),
 "AB_BC_closed": ({},{(1,2):4,(2,1):4,(2,3):4,(3,2):4}),
 "CA_delay": ({(3,1):5},{}),
 "BD_closed": ({},{(2,0):6}),
 "DB_delay": ({(0,2):5},{})
}
EMPTY=(0,0,0,0,0)
ALL=DEV|HELD

def itinerary(tour):
    a,u,b,v,home=tour
    return [] if not a else ([(a,u),(0,0)] if not b else
        [(a,u)]+([(0,0)] if home else [])+[(b,v),(0,0)])

def run(tour,scene):
    extra,closures=scene
    here=0
    now=drive=0
    on=[0,0,0,0]
    effects=[]
    stops=itinerary(tour)
    for i,(dest,q) in enumerate(stops):
        if (here,dest) in closures and now>=closures[here,dest]:
            effects.append([here,dest,now,None,0])
            return on,drive,"interrupted",effects
        length=T[here][dest]+extra.get((here,dest),0)
        done=now+length+int(i+1<len(stops))
        useful=q if dest and done<=DEAD[dest] else 0
        on[dest]+=useful
        effects.append([here,dest,now,done,useful])
        drive+=length
        now=done
        here=dest
    return on,drive,"unused" if not tour[0] else "returned" if now<=SHIFT else "late_return",effects

def generate():
    yield EMPTY
    for a in range(1,4):
        for u in range(1,N[a]+1):
            yield a,u,0,0,0
    for a,b in it.permutations(range(1,4),2):
        for u in range(1,N[a]+1):
            for v in range(1,min(N[b],4-u)+1):
                for home in (0,1):
                    yield a,u,b,v,home

def min4(on):
    return min(on[1]*2,on[2],on[3])

def payload(tour):
    a,u,b,v,_=tour
    x=[0,0,0,0]
    x[a]+=u
    x[b]+=v
    return x

def summarize(pair,states,detail=False):
    s=[states[t] for t in pair]
    on=[sum(z) for z in zip(*(v[0] for v in s),strict=True)]
    out=dict(delivered=on[1:],total=sum(on),min4=min4(on),vulnerable=on[3])
    if detail:
        out.update(driving_ticks=sum(v[1] for v in s),truck_status=[v[2] for v in s],
                   legs=[v[3] for v in s])
    return out

def criteria(pair,states):
    n=summarize(pair,states["nominal"],True)
    values=[summarize(pair,states[s]) for s in DEV]
    nom=(n["total"],n["min4"],n["vulnerable"],-n["driving_ticks"])
    rob=(min(v["min4"] for v in values), min(v["total"] for v in values),
         sum(v["total"] for v in values),sum(v["vulnerable"] for v in values),-n["driving_ticks"])
    return nom,rob

def main():
    all_routes=sorted(t for t in generate() if t==EMPTY or
      (lambda s:s[0]==payload(t) and s[2]=="returned")(run(t,DEV["nominal"])))
    states={s:{t:run(t,scene) for t in all_routes} for s,scene in ALL.items()}
    choice={}
    counts={}
    for action in ("direct","flex"):
        routes=[t for t in all_routes if action=="flex" or (not t[2] or t[4])]
        counts[action]={"routes":len(routes),"paired_plans":0}
        best=[None,None]
        for pair in it.combinations_with_replacement(routes,2):
            if any(a+b>n for a,b,n in zip(payload(pair[0]),payload(pair[1]),N,strict=True)):
                continue
            counts[action]["paired_plans"]+=1
            for i,key in enumerate(criteria(pair,states)):
                if best[i] is None or key>best[i][0]:
                    best[i]=(key,pair)
        for name,(rank,pair) in zip(("nominal","robust"),best,strict=True):
            choice[action+"/"+name]={"pair":pair,"rank":rank,
                "design":{s:summarize(pair,states[s],True) for s in DEV},
                "held":{s:summarize(pair,states[s],True) for s in HELD}}
    print(json.dumps(dict(counts=counts,choice=choice),sort_keys=True,indent=2))

if __name__=="__main__":
    main()
