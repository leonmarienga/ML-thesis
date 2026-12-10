"""Independent direct trace and brute objective reconstruction; no import of run.py."""
import csv,itertools,random,sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
d=Path(sys.argv[1])
def scenarios(seed,n,c):
    r=random.Random(seed);out=[]
    for _ in range(n):
        first=r.randrange(2); second=first if c else r.randrange(2);upper=3 if c else 6
        out.append((first,second,r.randint(1,upper),r.randint(1,upper)))
    return out
def route(s,pq,extra):
    p,q=pq; starts=s[:2]; a,b=s[2:]; z=[0]*8
    for i in range(2): 
        z[starts[0]+i]+=a*8*p
        z[starts[0]+i+2]+=a*8*(8-p)
    for i,k in enumerate((1,2,1)):
        bscale=(5 if extra else 4)*b*k
        z[starts[1]+i]+=bscale*q
        z[starts[1]+i+1]+=bscale*(8-q)
    return z
def measurements(s,seed):
    r=random.Random(seed)
    return [(x,[max(0,y+r.choice((-64,0,0,64))) for y in route(x,(6,2),False)]) for x in s]
def choose(rows,src=None):
    def value(k):
        s=sum(sum((x-y)**2 for x,y in zip(route(evt,k,False),t)) for evt,t in rows)*64
        if src is not None:s+=len(rows)*8*128**2*sum((x-y)**2 for x,y in zip(src,k))
        return s,sum((x-4)**2 for x in k),k
    return min(itertools.product(range(9),repeat=2),key=value)
lookup={}
settings={'distinct_nominal':(0,(6,2),False),'coincident_nominal':(1,(6,2),False),
    'distinct_shifted':(0,(2,6),False),'coincident_shifted':(1,(2,6),False),
    'distinct_omitted_local':(0,(6,2),True)}
fit={}; inputs={}
for draw in range(8):
    base=2026121000+draw*100
    source=choose(measurements(scenarios(base+1,48,False),base+2))
    for c in (0,1):
        inputs[draw,c]=scenarios(base+7+2*c,128,c)
        train=measurements(scenarios(base+3+2*c,16,c),base+4+2*c)
        for size in (4,16):
            fit[draw,('coincident' if c else 'diverse'),size]={'split':(4,4),'source':source,
                'local':choose(train[:size]),'shrink':choose(train[:size],source)}
sums=defaultdict(lambda:[0]*6)
with (d/'DRAW_RESULTS.csv').open() as f:
 for r in csv.DictReader(f):
    draw=int(r['draw']); s=r['fit_design']; n=int(r['n']); case=r['world']; method=r['policy']
    k=(draw,s,n,case,method); assert k not in lookup and int(r['count'])==128; lookup[k]=1
    args=fit[draw,s,n][method]
    assert args==(int(r['upstream_eighths']),int(r['local_eighths']))
    h,truth,extra=settings[case]
    sums1=[0]*6
    for event in inputs[draw,h]:
        t=route(event,truth,extra);p=route(event,args,False)
        assert sum(p)==128*sum(event[2:]) and min(p)>=0
        if extra:assert sum(t)-sum(p)==32*event[3]
        else:assert sum(t)==sum(p)
        e=(abs(max(t)-max(p)),sum(abs(i-j) for i,j in zip(t,p)),abs(sum(t)-sum(p)),
           max(t)>=512,max(t)>=512 and max(p)<512,max(t)<512 and max(p)>=512)
        for i,v in enumerate(e):sums1[i]+=v
    for i,col in enumerate(('peak_abs128','trace_abs128','volume_abs128','truth_alerts','misses','false_alerts')):
        assert sums1[i]==int(r[col]),(k,col)
        sums[s,n,case,method][i]+=sums1[i]
assert len(lookup)==640 and len(sums)==80
def delta(x,n,c):
 a=sums[x,n,c,'shrink'][0];b=sums[x,n,c,'local'][0]
 return F(a-b,8*128*128)
with Path(sys.argv[2]).open('x',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(('fit','training_events','world','policy','peak_mae','trace_mae','volume_mae','actual_alerts','misses','false_alerts'))
 for (s,n,c,p),a in sorted(sums.items()):
    w.writerow((s,n,c,p,f'{a[0]/131072:.8f}',f'{a[1]/1048576:.8f}',f'{a[2]/131072:.8f}',*a[3:]))
ds=[(s,n,c,delta(s,n,c)) for s in ('coincident','diverse') for n in (4,16) for c in settings]
print('Verified 640 aggregate rows by direct convolution and brute-force fitting.')
print(f'Shrink versus local: {sum(x[-1]<0 for x in ds)} better, {sum(x[-1]==0 for x in ds)} equal, {sum(x[-1]>0 for x in ds)} worse.')
for x,n,c,v in ds:print(x,n,c,f'{float(v):+.6f}')
