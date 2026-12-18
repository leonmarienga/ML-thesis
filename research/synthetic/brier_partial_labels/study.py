from fractions import Fraction as F
from itertools import product

ROWS=((10,30,1),(10,20,0),(20,10,0),(10,60,None),(40,20,None),(15,45,None),(20,25,None),(30,10,None),(5,35,None))
KNOWN=ROWS[:3]
MISSING=ROWS[3:]
def diff(a,b,y):
    return (b-100*y)**2-(a-100*y)**2

def endpoints(bounds,fixed=None):
    fixed=fixed or {}
    n=len(ROWS)
    base=sum(diff(a,b,y) for a,b,y in KNOWN)
    base+=sum(diff(a,b,fixed.get(i,0)) for i,(a,b,_) in enumerate(MISSING))
    slope=sorted(-200*(b-a) for i,(a,b,_) in enumerate(MISSING) if i not in fixed)
    ks=[k-sum(fixed.values()) for k in bounds if 0<=k-sum(fixed.values())<=len(slope)]
    if not ks:return None
    low=min(base+sum(slope[:j]) for j in ks)
    high=max(base+sum(slope[len(slope)-j:]) for j in ks)
    direct=[]
    for y in product((0,1),repeat=len(MISSING)):
        if sum(y) not in bounds or any(y[i]!=v for i,v in fixed.items()):continue
        roster=(*KNOWN,*((a,b,t) for (a,b,_),t in zip(MISSING,y)))
        c0=sum((F(a,100)-z)**2 for a,_,z in roster)
        c1=sum((F(b,100)-z)**2 for _,b,z in roster)
        direct.append((c1-c0)/n)
    ans=(F(low,10000*n),F(high,10000*n))
    assert ans==(min(direct),max(direct))
    return ans

def out(x):return f"{float(x):.6f}"
def fmt(ab): return ",".join(map(out,ab))
def width(ab):return ab[1]-ab[0]
def main():
    print("complete-only",out(F(sum(diff(a,b,y) for a,b,y in KNOWN),30000)))
    for k in range(7):
        print("count",k,fmt(endpoints([k])))
    for label,ks in [("free",range(7)),("1-2",range(1,3))]:
        print(label,fmt(endpoints(ks)))
        pairs=[[(i,y,endpoints(ks,{i:y})) for y in (0,1)] for i in range(6)]
        worst=[max(width(z) for _,_,z in pair if z) for pair in pairs]
        for i,val in enumerate(worst):print("audit",i+4,out(val))
        print("minimax audit slots",[i+4 for i,v in enumerate(worst) if v==min(worst)])
    print("All 33 endpoint sets cross-checked by direct Brier enumeration.")
if __name__=="__main__":main()
