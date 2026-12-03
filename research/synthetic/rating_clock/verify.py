from pathlib import Path
import csv
import math
from fractions import Fraction as F

rows=list(csv.DictReader(Path(__file__).with_name("RESULTS.csv").open()))
assert len(rows)==len({tuple(r[k] for k in ("width","step","alpha","noise")) for r in rows})==16
counts={}
for r in rows:
    L,dt=int(r["width"]),int(r["step"])
    a,e=F(r["alpha"]),F(r["noise"])
    n=L//dt
    # In support, h=10−16*t²/L²+8*t⁴/L⁴.
    H={i:(10-F(16*(i*dt)**2,L*L)+F(8*(i*dt)**4,L**4) if abs(i)<=n else 2)
       for i in range(-n-1,n+2)}
    O=[v+(-e if i%2 else e) for i,v in H.items()]
    scored=[]
    for j,i in enumerate(range(-n,n+1),1):
        t=i*dt
        derivative=F(32*(t**3-t*L*L),L**4)
        truth=H[i]+a*derivative
        # Express each local estimate as a weighted dot product on adjacent samples.
        stencil=[(0,1,0),(-F(1,2*dt),1+F(1,2*dt),0),(-F(1,4*dt),1,F(1,4*dt))]
        scored.append(tuple(abs(sum(x*y for x,y in zip(w,O[j-1:j+2]))-truth) for w in stencil))
    mae=[sum(s)/len(scored) for s in zip(*scored)]
    assert int(r["n"])==len(scored)
    assert mae==[F(r[k]) for k in ("static","backward","centered")]
    c=counts.setdefault(a,[0,0,0])
    c[0]+=mae[1]<mae[0]; c[1]+=mae[2]<mae[0]; c[2]+=1
assert set(counts)=={F(0),F(1,2)} and all(c[2]==8 for c in counts.values())
print("16 rational rows and derivative stencils verified; improvement counts:",counts)
