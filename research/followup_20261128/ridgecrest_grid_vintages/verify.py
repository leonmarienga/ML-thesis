"""Independently reconcile corner ledger and paired estimates, optionally with XML."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from pathlib import Path
import re,sys

d=Path(__file__).resolve().parent
j=json.loads((d/"checks.json").read_text())
total=0
samples=[]
for clock,m in j["maps"].items():
    assert int(m["grid"]["nlat"])*int(m["grid"]["nlon"])==m["node_count"]
    if len(sys.argv)>1:
        pattern={}
        for q in m["samples"]:
            for c in q["corners"]:
                key=(c["longitude"],c["latitude"])
                pattern[key]=(c["mmi"],c["pga_pct_g"])
        seen=set()
        with (Path(sys.argv[1])/f"{clock}-grid.xml").open() as xml:
            for line in xml:
                if re.match(r"^-\d+\.\d{4}\s",line):
                    lng,lat,mmi,pga,*_=line.split()
                    k=(lng,lat)
                    if k in pattern:
                        assert k not in seen and (mmi,pga)==pattern[k]
                        seen.add(k)
        assert seen==set(pattern)
    s=[]
    with localcontext() as ctx:
        ctx.prec=60
        for q in m["samples"]:
            c=q["corners"]
            assert len(c)==4 and q["status"]=="paired_support"
            xy=list(map(D,q["probe"]))
            xx=[D(z["longitude"]) for z in c]
            yy=[D(z["latitude"]) for z in c]
            assert xx[0]==xx[2] and xx[1]==xx[3] and yy[0]==yy[1] and yy[2]==yy[3]
            u=(xy[0]-xx[0])/(xx[1]-xx[0])
            v=(xy[1]-yy[0])/(yy[2]-yy[0])
            near=min([( (x-xy[0])**2+(y-xy[1])**2,i) for i,(x,y) in enumerate(zip(xx,yy))])[1]
            assert near==q["nearest_corner_index"]
            assert sum(F(z["weight"]) for z in c)==1
            est={}
            for k in ("mmi","pga_pct_g"):
                z=list(map(lambda a:D(a[k]),c))
                south=z[0]+u*(z[1]-z[0]);north=z[2]+u*(z[3]-z[2])
                expected=south+v*(north-south)
                f=F(q["bilinear_"+k]); decimal=D(f.numerator)/D(f.denominator)
                assert abs(decimal-expected)<D("1e-50")
                est[k]=(f,F(c[near][k]))
            s.append(est)
            total+=len(c)
    samples.append(s)
for a,b,r in zip(*samples,j["paired"],strict=True):
    assert r["pair_available"]
    for k in ("mmi","pga_pct_g"):
        for t,method in enumerate(("bilinear","nearest")):
            assert b[k][t]-a[k][t]==F(r[f"delta_{method}_{k}"])
assert total==32
print("PASS: 32 ledger corner instances, eight Decimal estimates per edition and every paired delta.")
if len(sys.argv)>1:
    print("PASS: all saved corner values found directly in pinned native XML text.")
