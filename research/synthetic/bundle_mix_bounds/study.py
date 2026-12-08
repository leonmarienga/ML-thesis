import hashlib,itertools,json
from collections import defaultdict

def scen():
    return [x for x in itertools.product(range(5),repeat=3) if sum(x)==6]
def plans():
    local=[(a,b) for a,b in itertools.product(range(5),repeat=2) if a+b<=4]
    return [p for p in itertools.product(local,repeat=3) if all(sum(y[k] for y in p)<=6 for k in (0,1))]
def service(p,x):
    return tuple(min(a,w)+min(b,4-w) for (a,b),w in zip(p,x))

def run():
    scenarios=scen(); ps=plans()
    ledger=[]
    table=defaultdict(dict)
    for p in ps:
        for x in scenarios:
            y=service(p,x)
            ledger.append([p,x,y])
            table[p][x]=y
    subsets={"aggregate":scenarios,**{f"zone1_a_{k}":[x for x in scenarios if x[0]==k] for k in range(5)}}
    result={}
    for label,worlds in subsets.items():
        row={}
        if not worlds:
            result[label]=dict(worlds=0)
            continue
        for p in ps:
            y=[table[p][x] for x in worlds]
            a=min(map(sum,y))
            m=min(map(min,y))
            row[p]=(a,m,next(x for x in worlds if sum(table[p][x])==a),next(x for x in worlds if min(table[p][x])==m))
        out={}
        for name,k in [("total",0),("min_zone",1)]:
            optimum=max(t[k] for t in row.values())
            ties=[dict(plan=p,other=t[1-k],witness=t[k+2],witness_service=table[p][t[k+2]])
                  for p,t in row.items() if t[k]==optimum]
            out[name]=dict(guarantee_units=optimum,ties=ties)
        balanced=((2,2),)*3
        result[label]=dict(worlds=len(worlds),fungible_balanced=dict(total=12,min_zone=4),
                           useful_balanced=dict(total=row[balanced][0],min_zone=row[balanced][1]),
                           exact=out)
    h=hashlib.sha256(json.dumps(ledger,separators=(",",":")).encode()).hexdigest()
    return dict(plans=len(ps),scenarios=len(scenarios),ledger_rows=len(ledger),ledger_sha256=h,summary=result)
if __name__=="__main__": print(json.dumps(run(),sort_keys=True,indent=2))
