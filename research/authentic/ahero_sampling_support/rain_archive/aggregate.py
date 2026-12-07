"""Ahero area-weighted archived daily rainfall: no retrospective clock promotion."""
from collections import defaultdict
import csv
from hashlib import sha256
from math import atanh, floor, ceil, radians, sin, sqrt, fsum
import json
from pathlib import Path
from sys import argv
import numpy as np
from osgeo import gdal

gdal.UseExceptions()
TARGET_MASK="4312f849631be3ce42a69594b2c5dc7e01c44c733ccbc743201ae3671861d287"
E2=.0066943799901413165
DEG=.05
A=6378.137**2*(1-E2)
def primitive(y):
    u=sin(radians(y));e=sqrt(E2)
    return .5*(u/(1-E2*u*u)+atanh(e*u)/e)
def rect(w,s,e,n):
    return A*radians(e-w)*(primitive(n)-primitive(s))
def grid(d):
    G=d.GetGeoTransform()
    s=d.GetSpatialRef()
    assert s is not None and s.IsGeographic() and s.GetAuthorityCode(None)=="4326"
    assert G[2]==G[4]==0 and G[1]>0 and G[5]<0 and d.RasterCount==1
    return G

def mask_data(path):
    d=gdal.Open(str(path));g=grid(d)
    b=d.ReadAsArray()
    assert np.isin(b,(0,1)).all() and np.count_nonzero(b)==13833
    rows,cols=np.where(b==1)
    assert abs(g[1]-1/240)<1e-12 and abs(g[5]+1/240)<1e-12
    i=(38-g[3])*240;j=(g[0]+19)*240
    assert abs(i-round(i))<1e-8 and abs(j-round(j))<1e-8
    fingerprint=sha256(np.stack((rows+round(i),cols+round(j)),axis=1).astype("<i4").tobytes()).hexdigest()
    assert fingerprint==TARGET_MASK
    cells=[(g[0]+c*g[1],g[3]+(r+1)*g[5],g[0]+(c+1)*g[1],g[3]+r*g[5]) for r,c in zip(rows,cols)]
    return cells

def bounded(i,op):
    return int(round(i)) if abs(i-round(i))<1e-8 else op(i)
def weights(cells,west,north,xres=DEG,yres=-DEG):
    wmap=defaultdict(float)
    for w,s,e,n in cells:
        c0,c1=bounded((w-west)/xres,floor),bounded((e-west)/xres,ceil)
        r0,r1=bounded((n-north)/yres,floor),bounded((s-north)/yres,ceil)
        local=[]
        for r in range(r0,r1):
            latn=north+r*yres;lats=latn+yres
            for c in range(c0,c1):
                lonw=west+c*xres;lone=lonw+xres
                piece=(max(w,lonw),max(s,lats),min(e,lone),min(n,latn))
                if piece[0]<piece[2] and piece[1]<piece[3]:
                    a=rect(*piece)
                    wmap[r,c]+=a;local.append(a)
        assert abs(fsum(local)-rect(w,s,e,n))<1e-9
    return dict(wmap)
def scan(d,band,cells,W,N,X,Y,ro,co):
    wmap=weights(cells,W,N,X,Y)
    r0=min(r for r,c in wmap)-ro;r1=max(r for r,c in wmap)-ro
    c0=min(c for r,c in wmap)-co;c1=max(c for r,c in wmap)-co
    assert 0<=r0<=r1<d.RasterYSize and 0<=c0<=c1<d.RasterXSize
    data=band.ReadAsArray(c0,r0,c1-c0+1,r1-r0+1)
    members=[];read=[];nd=band.GetNoDataValue()
    for (r,c),wt in sorted(wmap.items()):
        a=float(data[r-ro-r0,c-co-c0])
        if not(np.isfinite(a) and a>=0 and a!=nd): continue
        members.append(wt);read.append(wt*a)
    full=fsum(wmap.values())
    assert abs(full-fsum(rect(*cell) for cell in cells))<1e-7
    assert abs(2956.091057465-full)<1e-6
    return (len(members),len(wmap),fsum(members),full,fsum(read)/full)
def score(d,geo,cells,common_west,common_north):
    G=grid(d)
    assert abs(G[1]-DEG)<1e-8 and abs(G[5]+DEG)<1e-8
    co=round((G[0]-common_west)/DEG);ro=round((G[3]-common_north)/(-DEG))
    sw=common_west+co*DEG;sn=common_north-ro*DEG
    err=[G[0]-sw,G[3]-sn,
         G[0]+d.RasterXSize*G[1]-(sw+d.RasterXSize*DEG),
         G[3]+d.RasterYSize*G[5]-(sn-d.RasterYSize*DEG)]
    assert max(map(abs,err))<=1e-5
    band=d.GetRasterBand(1)
    nodata=band.GetNoDataValue();scale=band.GetScale();offset=band.GetOffset()
    unit=band.GetUnitType().lower().strip()
    assert unit in {"", "mm", "mm/day", "mm/d", "mm day-1", "millimeters", "millimetres"}
    assert scale is None or scale==1
    assert offset is None or offset==0
    n,m,va,area,mm=scan(d,band,cells,common_west,common_north,DEG,-DEG,ro,co)
    nn,mn,vn,an,mn_mm=scan(d,band,cells,G[0],G[3],G[1],G[5],0,0)
    complete=n==m and nn==mn
    return dict(status="complete" if complete else "partial_support",
         support_area_km2=round(area,9),valid_area_km2=round(va,9),rain_count=n,weighted_cells=m,
         mean_mm=round(mm,9) if complete else None,
         stored_affine_mean_mm=round(mn_mm,9) if complete else None,
         stored_affine_minus_nominal_mm=round(mn_mm-mm,9) if complete else None,
         stored_affine_valid_area_km2=round(vn,9),stored_affine_valid_cells=nn,stored_affine_weighted_cells=mn,
         metadata=dict(gt=G,shape=[d.RasterYSize,d.RasterXSize],unit_text=unit,nodata=nodata,scale=scale,offset=offset,
                       tifftag_datetime=d.GetMetadataItem("TIFFTAG_DATETIME"),max_nominal_edge_shift_deg=max(map(abs,err))))
if __name__=="__main__":
    mask,objects,data,ledger,out=map(Path,argv[1:])
    items=list(csv.DictReader(objects.open(),delimiter="\t"))
    led={r["key"]:r for r in csv.DictReader(ledger.open(),delimiter="\t")}
    assert len(items)==8 and len(led)==8
    C=mask_data(mask)
    receipt={};W,N=-180.0,60.0
    for v in items:
        k=v["key"];p=data/(k+".tif");record=led[k]
        if not p.is_file():
            receipt[k]=dict(status=record["status"],mean_mm=None);continue
        assert record["status"]=="200_tiff" and p.stat().st_size==int(record["bytes"])
        assert sha256(p.read_bytes()).hexdigest()==record["sha256"],k
        d=gdal.Open(str(p))
        try:
            g=grid(d)
            receipt[k]=score(d,record,C,W,N)
        except (AssertionError,RuntimeError,AttributeError) as e:
            receipt[k]=dict(status="metadata_or_support_reject",error_class=type(e).__name__,mean_mm=None)
        finally:
            d=None
    rows=[];tot=[]
    for f in ("18","19"):
        for day in ("21","22"):
            t,q,r=(receipt[k]["mean_mm"] for k in (f"c3g_{f}_{day}",f"sat_{day}",f"rnl_{day}"))
            valid=all(receipt[k]["mean_mm"] is not None for k in (f"c3g_18_{day}",f"c3g_19_{day}",f"sat_{day}",f"rnl_{day}"))
            rows.append(dict(cycle=f,day=day,forecast_mm=t,sat_mm=q,rnl_mm=r,
                    forecast_minus_sat=round(t-q,9) if valid else None,forecast_minus_rnl=round(t-r,9) if valid else None))
        a,b=rows[-2:]
        totals={k:round(a[k]+b[k],9) if a[k] is not None and b[k] is not None else None
                for k in ("forecast_mm","sat_mm","rnl_mm","forecast_minus_sat","forecast_minus_rnl")}
        tot.append(dict(cycle=f,**totals))
    out.write_text(json.dumps(dict(inputs=receipt,pairs=rows,two_day_totals=tot,
       availability="retrospective_only_nominal_cycles_not_publication"),indent=2,sort_keys=True)+"\n")
