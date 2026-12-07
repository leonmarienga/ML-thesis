"""Forward-target closure independently checks selected masks and snap choices."""
from hashlib import sha256
from math import atan2,cos,radians,sin,sqrt
from pathlib import Path
from sys import argv
import json
import numpy as np
from osgeo import gdal

gdal.UseExceptions()
d,a=(gdal.Open(n) for n in argv[1:3])
result=json.loads(Path(argv[3]).read_text())
xoff,dx,_,yoff,_,dy=d.GetGeoTransform()
rows,cols=d.RasterYSize,d.RasterXSize
r0,c0,h,w=result["attempts"][-1]["window_native_ix"]
D=d.ReadAsArray(c0,r0,w,h)
A=a.ReadAsArray(c0,r0,w,h)
rr,cc=np.indices((h,w))
# Count directions from clockwise angular indexes instead of using predecessor offsets.
angle_codes=np.log2(np.maximum(D,1))
valid=np.isin(D,[2**i for i in range(8)])
theta=angle_codes*(np.pi/4)
vr=np.rint(np.sin(theta)).astype(int);vc=np.rint(np.cos(theta)).astype(int)
nr,nc=rr+vr,cc+vc
present=valid & (0<=nr)&(nr<h)&(0<=nc)&(nc<w)
targets=np.where(present,nr*w+nc,h*w).ravel()
lut=np.arange(h*w).reshape(h,w)
attempt=result["attempts"][-1]
assert attempt["disposition"]=="geometry_pass"
def local(rc):
    r,c=rc
    return int(lut[r-r0,c-c0])
def global_pos(p):
    i,j=divmod(p,w)
    return i+r0,j+c0
def lonlat(p):
    r,c=global_pos(p)
    return xoff+(c+.5)*dx,yoff+(r+.5)*dy
def dist(q,s):
    # Central angle from 3-D normalized coordinates rather than haversine.
    def xyz(p):
        l,t=map(radians,p);return np.array([cos(t)*cos(l),cos(t)*sin(l),sin(t)])
    u,v=xyz(q),xyz(s)
    return 6371.0088*atan2(float(np.linalg.norm(np.cross(u,v))),float(np.dot(u,v)))
def closure(p):
    taken=np.zeros(h*w+1,dtype=bool);taken[p]=True
    for rounds in range(h*w):
        new=taken[:h*w] | taken[targets]
        if np.array_equal(new,taken[:h*w]):break
        taken[:h*w]=new
    assert not taken[-1]
    return taken[:h*w].reshape(h,w),rounds
def verify(v):
    p=local(v["global_row_col"]);s,rounds=closure(p)
    rr2,cc2=np.where(s)
    coords=np.stack((rr2+r0,cc2+c0),axis=1).astype("<i4")
    digest=sha256(coords.tobytes()).hexdigest()
    assert digest==v["mask_sha256"] and s.sum()==v["reverse_count"]==v["acc_reported"]==A.ravel()[p]
    assert not (np.any(s[[0,-1],:]) or np.any(s[:,[0,-1]]))
    # Independent two-node Gauss--Legendre angular integration.
    e2=.0066943799901413165
    lat=np.radians(yoff+(rr2+r0+.5)*dy)
    da=radians(abs(dy))/2
    z=lat[:,None]+np.array([-1,1])[None,:]*da/sqrt(3)
    area=6378.137**2*(1-e2)*radians(dx)*da*np.sum(np.cos(z)/(1-e2*np.sin(z)**2)**2)
    assert abs(area-v["area_km2"])<1e-6
    return s,rounds,round(float(area),9),digest
anchor,rounds,area,digest=verify(attempt["anchor_mask"])
anchor_cell=local(attempt["anchor_mask"]["global_row_col"])
downlon,downlat=attempt["controls"]["downstream"]
downcell=local((int((downlat-yoff)/dy),int((downlon-xoff)/dx)))
fp=anchor_cell
for step in range(attempt["controls"]["chain_to_next_steps"]):
    assert fp!=downcell and fp<h*w
    fp=int(targets[fp])
assert fp==downcell
base=np.flatnonzero(anchor.ravel() & valid.ravel() & (A.ravel()>A.ravel()[anchor_cell]/2) & (A.ravel()!=4294967295))
for v in attempt["queries"].values():
    q=v["query"]; choices=[]
    for p in base:
        ll=lonlat(p)
        if abs(ll[0]-q[0])>.011 or abs(ll[1]-q[1])>.011:continue
        offset=dist(ll,q)
        if offset<=1:choices.append((offset,global_pos(p),p))
    choices.sort()
    assert [list(x[1]) for x in choices]==[u["global_row_col"] for u in v["candidates"]]
    assert all(abs(x[0]-u["distance_km"])<1e-8 for x,u in zip(choices,v["candidates"]))
outlets={}
primary,_,_,_=verify(attempt["outlets"]["primary"])
assert np.all(~primary|anchor)
for k,v in attempt["outlets"].items():
    s,r,area,digest=verify(v)
    assert abs(np.count_nonzero(s&primary)/np.count_nonzero(s|primary)-v["jaccard_vs_primary"])<1e-10
    outlets[k]=dict(hash=digest,rounds=r,area_km2=area)
rp,cp=np.where(primary)
info=dict(outlets=outlets,anchor_rounds=rounds,anchor_not_primary=int(np.count_nonzero(anchor & ~primary)),
          primary_bounds_lon_lat=[xoff+(cp.min()+c0)*dx,yoff+(rp.max()+r0+1)*dy,xoff+(cp.max()+c0+1)*dx,yoff+(rp.min()+r0)*dy],
          checked_candidate_sets=len(attempt["queries"]),primary_native_cells=int(np.count_nonzero(primary)))
print(json.dumps(info,indent=2,sort_keys=True))
if len(argv)>4:
    # Regenerable private mask, complete georeferencing and no source raster values.
    out=gdal.GetDriverByName("GTiff").Create(argv[4],w,h,1,gdal.GDT_Byte,options=["COMPRESS=DEFLATE"])
    out.SetProjection(d.GetProjection())
    out.SetGeoTransform((xoff+c0*dx,dx,0,yoff+r0*dy,0,dy))
    out.GetRasterBand(1).WriteArray(primary.astype(np.uint8))
    out.FlushCache()
