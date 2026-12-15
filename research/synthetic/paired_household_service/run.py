"""Fictional two-zone kit/loose evidence and endpoint comparison."""
from itertools import product
import json

def zone(n,k,a,b):
    if min(k,a,b)<0 or k+max(a,b)>n:
        raise ValueError("inconsistent receipt")
    rem=n-k
    return k+max(0,a+b-rem),k+min(a,b)

def build():
    plans = []
    local = [v for v in product(range(5),repeat=3) if v[0]+max(v[1:])<=4]
    for z in product(local,repeat=2):
        k,a,b=map(sum,zip(*z))
        if k+a>4 or k+b>4:
            continue
        units = [2*c+x+y for c,x,y in z]
        lo,hi=map(min,zip(*(zone(4,*row) for row in z)))
        plans.append((sum(units), min(units), k, lo, hi, (*z[0],*z[1])))
    table={}
    for budget,e in product(range(6,13),range(3)):
        fits=[(total,unit_min,lo,hi,total+k*e,plan) for total,unit_min,k,lo,hi,plan in plans if total+k*e<=budget]
        def best(idx):
            q=min(fits,key=lambda r:(-r[idx],-r[0],r[4],r[5]))
            return dict(zip(("units","minimum_zone_units","guaranteed_minimum_pairs","possible_minimum_pairs","handling","plan"),q))
        points=set((r[0],r[2]) for r in fits)
        frontier=sorted((x,y) for x,y in points if not any(a>=x and b>=y and (a,b)!=(x,y) for a,b in points))
        table[f"{budget}:{e}"]=dict(fits=len(fits),baseline=best(1),guarantee=best(2),possible=best(3),frontier=frontier)
    return {"cells":table,"stock_feasible_plans":len(plans)}

if __name__=="__main__":
    print(json.dumps(build(),indent=2,sort_keys=True))
