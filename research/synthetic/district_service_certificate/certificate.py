from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

D = (8, 4, 4)
FLOOR = tuple((x+1)//2 for x in D)
PARTS = (((0,1),(2,)), ((0,),(1,2)))

def certificate(receipt, groups, cap, stock):
    if len(receipt)!=len(groups) or not all(type(x) is int and x>=0 for x in receipt) or sum(receipt)>stock:
        raise ValueError("inconsistent receipt")
    certain, possible = True, True
    lows, highs = {}, {}
    for r, grp in zip(receipt, groups):
        maximum = sum(cap[i] for i in grp)
        if r > maximum:
            raise ValueError("receipt exceeds capacity")
        for i in grp:
            lows[i] = max(0,r-maximum+cap[i])
            highs[i] = min(r,cap[i])
        possible &= all(cap[i]>=FLOOR[i] for i in grp) and r>=sum(FLOOR[i] for i in grp)
        certain &= all(lows[i]>=FLOOR[i] for i in grp)
    return ("guaranteed" if certain else "unresolved" if possible else "infeasible"), lows, highs

def main():
    count = Counter()
    examples = {}
    for b,stock,groups in product((0,1,2),(6,8,10),PARTS):
        cap = (8,b,4)
        receipts = defaultdict(list)
        for x in product(*(range(c+1) for c in cap)):
            if sum(x)<=stock:
                receipts[tuple(sum(x[i] for i in g) for g in groups)].append(x)
        for receipt, worlds in receipts.items():
            state, lo, hi = certificate(receipt,groups,cap,stock)
            true = [all(q>=f for q,f in zip(x,FLOOR)) for x in worlds]
            expected = "guaranteed" if all(true) else "unresolved" if any(true) else "infeasible"
            assert state==expected
            assert all(lo[i]==min(x[i] for x in worlds) and hi[i]==max(x[i] for x in worlds) for i in range(3))
            coarse = all(2*r>=sum(D[i] for i in g) for r,g in zip(receipt,groups))
            count[coarse,state]+=1
            if coarse and (b,stock,groups)==(2,8,PARTS[1]):
                examples[receipt] = (state, len(worlds), min(x for x,e in zip(worlds,true) if e), min(x for x,e in zip(worlds,true) if not e)) if state=="unresolved" else (state,len(worlds))
    for coarse in (False,True):
        for state in ("guaranteed","infeasible","unresolved"):
            print(f"reported_pass={int(coarse)} {state} = {count[coarse,state]}")
    print("distinct receipt cells",sum(count.values()))
    print("A|BC stock 8, B cap 2, examples:", sorted(examples.items()))
    for bad in ((-1,0),(9,0),(8,8),(0,), (0.0,0)):
        try:
            certificate(bad,PARTS[1],(8,2,4),10)
        except ValueError:
            continue
        raise AssertionError("Invalid receipt accepted")
    print("5 inconsistent receipt fixtures rejected")

if __name__=="__main__":
    main()
