"""Hard-independent rainfall verification on exactly nested 15s/0.05° grids."""
import json,csv
from math import radians,sqrt
from pathlib import Path
from sys import argv
import numpy as np
from osgeo import gdal
gdal.UseExceptions()
mask,data,receipt,obj=map(Path,argv[1:])
m=gdal.Open(str(mask));g=m.GetGeoTransform()
r,c=np.where(m.ReadAsArray()==1)
n=g[3]+r*g[5];s=n+g[5]
w=g[0]+c*g[1]; e=w+g[1]
t=(n+s)/2;l=(w+e)/2
x=radians(abs(g[5]))/2
a=.0066943799901413165
lat=np.radians(t)[:,None]+x*np.array([-1.,1.])[None,:]/sqrt(3)
area=6378.137**2*(1-a)*radians(g[1])*x*np.sum(np.cos(lat)/(1-a*np.sin(lat)**2)**2,axis=1)
R=json.loads(receipt.read_text());rows={}
for k,v in R["inputs"].items():
    if v["status"]!="complete": continue
    d=gdal.Open(str(data/(k+".tif")));g=d.GetGeoTransform()
    W=-180+.05*round((g[0]+180)/.05)
    N=60-.05*round((60-g[3])/.05)
    i=np.floor((N-t)/.05).astype(int);j=np.floor((l-W)/.05).astype(int)
    assert np.all((n<=N-i*.05+1e-9)&(s>=N-(i+1)*.05-1e-9)&(w>=W+j*.05-1e-9)&(e<=W+(j+1)*.05+1e-9))
    z=d.ReadAsArray(int(j.min()),int(i.min()),int(j.max()-j.min()+1),int(i.max()-i.min()+1))
    u=z[i-i.min(),j-j.min()]
    assert np.all(np.isfinite(u)&(u>=0)&(u!=d.GetRasterBand(1).GetNoDataValue()))
    mm=float(np.average(u,weights=area))
    assert abs(mm-v["mean_mm"])<1e-7
    assert len(set(zip(i,j)))==v["weighted_cells"]
    assert abs(float(area.sum())-v["valid_area_km2"])<1e-6
    raw_num=raw_den=0.
    raw_n=0
    r0=int(np.floor((n.max()-g[3])/g[5]));r1=int(np.ceil((s.min()-g[3])/g[5]))
    c0=int(np.floor((w.min()-g[0])/g[1]));c1=int(np.ceil((e.max()-g[0])/g[1]))
    zz=d.ReadAsArray(c0,r0,c1-c0,r1-r0)
    for ii in range(r0,r1):
        U=np.minimum(n,g[3]+ii*g[5]);V=np.maximum(s,g[3]+(ii+1)*g[5])
        H=np.radians(np.maximum(0,U-V))/2
        phi=np.radians((U+V)/2)[:,None]+H[:,None]*np.array([-1.,1.])[None,:]/sqrt(3)
        wy=H*np.sum(np.cos(phi)/(1-a*np.sin(phi)**2)**2,axis=1)
        for jj in range(c0,c1):
            span=np.maximum(0,np.minimum(e,g[0]+(jj+1)*g[1])-np.maximum(w,g[0]+jj*g[1]))
            weight=6378.137**2*(1-a)*float(np.dot(wy,np.radians(span)))
            if not weight>0:continue
            val=float(zz[ii-r0,jj-c0])
            assert np.isfinite(val) and val>=0 and val!=d.GetRasterBand(1).GetNoDataValue()
            raw_den+=weight;raw_num+=weight*val;raw_n+=1
    # The main code suppresses sub-nanodegree slivers introduced by representation.
    # Those vanishing intersections cannot change the mean at the tolerance below.
    assert abs(raw_den-v["stored_affine_valid_area_km2"])<1e-6
    assert abs(raw_num/raw_den-v["stored_affine_mean_mm"])<1e-7
    rows[k]=round(mm,9)
planned={r["key"] for r in csv.DictReader(obj.open(),delimiter="\t")}
assert set(R["inputs"])==planned
assert len(R["pairs"])==4 and len(R["two_day_totals"])==2
for p in R["pairs"]:
    f,sat,rnl=f"c3g_{p['cycle']}_{p['day']}",f"sat_{p['day']}",f"rnl_{p['day']}"
    assert all((p[col] is None if k not in rows else abs(p[col]-rows[k])<1e-7)
               for col,k in (("forecast_mm",f),("sat_mm",sat),("rnl_mm",rnl)))
    both_days=set(k for k in planned if k.endswith("_"+p["day"]))
    for name,ref in (("forecast_minus_sat",sat),("forecast_minus_rnl",rnl)):
        assert (abs(p[name]-(rows[f]-rows[ref]))<1e-7) if both_days<=rows.keys() else p[name] is None
for total in R["two_day_totals"]:
    p,q=[x for x in R["pairs"] if x["cycle"]==total["cycle"]]
    for k in total.keys()-{"cycle"}:
        want=None if p[k] is None or q[k] is None else p[k]+q[k]
        assert (total[k] is None) if want is None else abs(total[k]-want)<1e-7
print(json.dumps(dict(method="fine-cell Gauss-Legendre weights; nominal containment and stored-affine overlap verified",
          native_cells=len(r),archive_objects_verified=len(rows),archive_means_mm=rows,paired_rows_checked=4,two_day_totals_checked=2),indent=2,sort_keys=True))
