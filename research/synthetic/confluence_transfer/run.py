"""Bounded synthetic transfer with integer-scaled confluence flow and no data inputs."""
from collections import defaultdict
from csv import writer
from hashlib import sha256
from pathlib import Path
import random, sys
N=8
GRID=tuple(range(9))
# Any rate is in eighths; pulse arrays in quarters. Traces are in 1/128 water units.
def pulse(start,mass,shape):
    a=[0]*N
    for i,x in enumerate(shape):a[start+i]=x*mass*(4//sum(shape))
    assert sum(a)==4*mass
    return tuple(a)
def make(seed,n,coincident):
    r=random.Random(seed)
    result=[]
    for _ in range(n):
        us=r.randrange(2)
        ls=us if coincident else r.randrange(2)
        m=3 if coincident else 6
        u=pulse(us,r.randint(1,m),(1,1))
        l=pulse(ls,r.randint(1,m),(1,2,1))
        result.append((u,l))
    return result
def design(pair,extra=False):
    u,l=pair
    ud=(0,0)+u[:-2]
    ld=(0,)+l[:-1]
    t=5 if extra else 4
    return [(32*ud[i]+8*t*ld[i],4*(u[i]-ud[i]),t*(l[i]-ld[i])) for i in range(N)]
def trace(pair,p,q,extra=False):
    return tuple(a+p*b+q*c for a,b,c in design(pair,extra))
def training(pairs,r):
    rows=[]
    for pair in pairs:
        y=trace(pair,6,2)
        z=[max(0,x+r.choice((-64,0,0,64))) for x in y]
        rows.append((pair,z))
    return rows
def fit(rows,prior=None):
    # Integer ridge: sum(e^2) * 64 + n * 8 * 128^2 * squared grid-index distance.
    bb=bc=cc=by=cy=0
    for pair,y in rows:
        for (a,b,c), z in zip(design(pair),y):
            bb+=b*b;bc+=b*c;cc+=c*c;by+=b*(z-a);cy+=c*(z-a)
    def key(z):
        p,q=z
        s=64*(bb*p*p+2*bc*p*q+cc*q*q-2*by*p-2*cy*q)
        if prior is not None:s+=len(rows)*8*128**2*((p-prior[0])**2+(q-prior[1])**2)
        return s,(p-4)**2+(q-4)**2,p,q
    return min(((p,q) for p in GRID for q in GRID),key=key)
WORLDS=(('distinct_nominal',False,6,2,False),('coincident_nominal',True,6,2,False),
        ('distinct_shifted',False,2,6,False),('coincident_shifted',True,2,6,False),
        ('distinct_omitted_local',False,6,2,True))
def main():
    out=Path(sys.argv[1]);out.mkdir()
    with (out/'draws.csv').open('w',newline='') as ff:
        w=writer(ff,lineterminator='\n')
        w.writerow('draw fit_design n world policy upstream_eighths local_eighths count peak_abs128 trace_abs128 volume_abs128 truth_alerts misses false_alerts'.split())
        for d in range(8):
            # Nonoverlapping namespaces; shared source and held among treatments within a draw.
            a=2026121000+100*d
            src=training(make(a+1,48,False),random.Random(a+2))
            source=fit(src)
            held={False:make(a+7,128,False),True:make(a+9,128,True)}
            for fit_type in (False,True):
                tr=training(make(a+3+2*fit_type,16,fit_type),random.Random(a+4+2*fit_type))
                for n in (4,16):
                    fits={'split':(4,4),'source':source,'local':fit(tr[:n]),'shrink':fit(tr[:n],source)}
                    for world,typ,p,q,extra in WORLDS:
                        for policy,(x,y) in fits.items():
                            totals=[0]*6
                            for pair in held[typ]:
                                o=trace(pair,p,q,extra); f=trace(pair,x,y)
                                total=sum(map(sum,pair))*32
                                assert sum(f)==total and min(f)>=0
                                assert sum(o)==total+(8*sum(pair[1]) if extra else 0)
                                ma,mf=max(o),max(f)
                                metrics=[abs(ma-mf),sum(abs(i-j) for i,j in zip(o,f)),abs(sum(o)-sum(f)),ma>=512,ma>=512>mf,mf>=512>ma]
                                totals=[i+int(j) for i,j in zip(totals,metrics)]
                            w.writerow((d,'coincident' if fit_type else 'diverse',n,world,policy,x,y,128,*totals))
if __name__=='__main__':main()
