"""Frozen HydroSHEDS geometry-only audit from native raster cells."""
from pathlib import Path
from sys import argv
from hashlib import sha256
from math import asin,atanh,cos,floor,ceil,radians,sin,sqrt
from collections import deque
import json
import numpy as np
from osgeo import gdal

gdal.UseExceptions()
DIR={1:(0,1),2:(1,1),4:(1,0),8:(1,-1),16:(0,-1),32:(-1,-1),64:(-1,0),128:(-1,1)}
ANCHOR=(34.90625,-.21875)
DOWN=(34.87708333333353,-.260416666666629)
BRIDGE=(34.920925,-.172314)
CROP=(34.65,-.75,36.10,.55)
EARTH_KM=6371.0088

def km(a,b):
    x,y,u,v=map(radians,[*a,*b])
    return EARTH_KM*2*asin(sqrt(sin((v-y)/2)**2+cos(y)*cos(v)*sin((u-x)/2)**2))

def area(lat,deg):
    # Integrate WGS84 meridian/prime-vertical area element over a cell.
    e2=6.6943799901413165e-3;e=sqrt(e2)
    def prim(y):
        s=sin(radians(y))
        return .5*(s/(1-e2*s*s)+atanh(e*s)/e)
    return 6378.137**2*(1-e2)*radians(deg)*(prim(lat+deg/2)-prim(lat-deg/2))

def open_pair(p):
    ds=[gdal.Open(str(x)) for x in p]
    assert all(d.GetSpatialRef().GetAuthorityCode(None)=="4326" and d.RasterCount==1 for d in ds)
    assert all((d.RasterYSize,d.RasterXSize)==(17520,17760) for d in ds)
    gt=ds[0].GetGeoTransform()
    assert gt==ds[1].GetGeoTransform() and gt[2]==gt[4]==0 and abs(gt[1]-1/240)<1e-12 and abs(gt[5]+1/240)<1e-12
    pairs=[(d.GetRasterBand(1).DataType,d.GetRasterBand(1).GetNoDataValue()) for d in ds]
    assert pairs==[(gdal.GDT_Byte,255),(gdal.GDT_UInt32,4294967295)]
    return ds,gt

class Crop:
    def __init__(self,ds,gt,expand):
        self.gt=gt
        w,s,e,n=CROP
        self.c0,self.r0,self.c1,self.r1=self.pixel_bounds(w-expand,s-expand,e+expand,n+expand)
        self.width=self.c1-self.c0;self.height=self.r1-self.r0
        self.d,self.a=[v.ReadAsArray(self.c0,self.r0,self.width,self.height) for v in ds]
        assert self.d.shape==self.a.shape==(self.height,self.width)
        assert set(np.unique(self.d)).issubset({*DIR,0,255})
        self.paths={}
    def pixel_bounds(self,w,s,e,n):
        x,dx,_,y,_,dy=self.gt
        # Geotransform values are stored as floating point; snap near-integral edges only.
        def edge(v,op):
            return round(v) if abs(v-round(v))<1e-8 else op(v)
        return(edge((w-x)/dx,floor),edge((n-y)/dy,floor),edge((e-x)/dx,ceil),edge((s-y)/dy,ceil))
    def point(self,p):
        r,c=p
        return self.gt[0]+(c+self.c0+.5)*self.gt[1],self.gt[3]+(r+self.r0+.5)*self.gt[5]
    def pixel(self,p):
        x,y=p
        return floor((y-self.gt[3])/self.gt[5])-self.r0,floor((x-self.gt[0])/self.gt[1])-self.c0
    def within(self,p):
        return 0<=p[0]<self.height and 0<=p[1]<self.width
    def forward(self,p):
        if p in self.paths: return self.paths[p]
        path=[]; seen=set()
        while self.within(p) and p not in seen:
            seen.add(p);path.append(p)
            d=DIR.get(int(self.d[p]))
            if d is None:
                self.paths[path[0]]=(path,"nodata" if self.d[p]==255 else "sink")
                return self.paths[path[0]]
            p=(p[0]+d[0],p[1]+d[1])
        self.paths[path[0]]=(path,"cycle" if p in seen else "edge")
        return self.paths[path[0]]
    def candidates(self,q,anchor):
        r,c=self.pixel(q)
        possible=[]
        for i in range(r-4,r+5):
            for j in range(c-4,c+5):
                p=(i,j)
                if not self.within(p):continue
                distance=km(q,self.point(p));acc=int(self.a[p])
                if distance<=1.0 and int(self.d[p]) in DIR and 2*acc>int(self.a[anchor]) and acc!=4294967295:
                    path,_=self.forward(p)
                    if anchor in path:
                        possible.append((distance,p))
        possible.sort()
        chain=all(v in self.forward(u)[0] or u in self.forward(v)[0] for _,u in possible for _,v in possible)
        return [p for _,p in possible],chain
    def upstream(self,root):
        found={root}; q=deque([root])
        while q:
            r,c=q.popleft()
            for k,(i,j) in DIR.items():
                n=(r-i,c-j)
                if self.within(n) and self.d[n]==k:
                    assert n not in found,"upstream cycle"
                    found.add(n);q.append(n)
        return found
    def digest(self,s):
        a=np.array(sorted((r+self.r0,c+self.c0) for r,c in s),dtype="<i4")
        return sha256(a.tobytes()).hexdigest()
    def summary(self,p,mask):
        lat=lambda r:self.point((r,0))[1]
        rowcounts=np.bincount(np.array([x[0] for x in mask]),minlength=self.height)
        area_km2=sum(int(n)*area(lat(r),self.gt[1]) for r,n in enumerate(rowcounts) if n)
        crop_edge=any(r in (0,self.height-1) or c in (0,self.width-1) for r,c in mask)
        acc=int(self.a[p])
        return dict(global_row_col=[p[0]+self.r0,p[1]+self.c0],lon_lat=self.point(p),
          acc_reported=acc,reverse_count=len(mask),area_km2=round(area_km2,9),
          crop_edge=crop_edge,verified=(len(mask)==acc and not crop_edge),mask_sha256=self.digest(mask))
    def execute(self):
        anc,down=self.pixel(ANCHOR),self.pixel(DOWN)
        controls=dict(anchor=self.point(anc),downstream=self.point(down),anchor_acc=int(self.a[anc]),downstream_acc=int(self.a[down]))
        path,stop=self.forward(anc)
        controls["chain_to_next_steps"]=path.index(down) if down in path else None
        controls["trace_stop"]=stop
        base=dict(window_native_ix=[self.r0,self.c0,self.height,self.width],controls=controls)
        if any(km(q,self.point(p))>1e-6 for q,p in ((ANCHOR,anc),(DOWN,down))) or down not in path[1:] or stop=="cycle":
            return base|dict(disposition="abstain_anchor_path")
        base["anchor_mask"]=self.summary(anc,self.upstream(anc))
        tests={};masks={};summaries={}
        coords={k:(BRIDGE[0]+dx,BRIDGE[1]+dy) for k,(dx,dy) in dict(primary=(0,0),east=(.001,0),north=(0,.001),west=(-.001,0),south=(0,-.001)).items()}
        options={}
        for k,q in coords.items():
            cand,chain=self.candidates(q,anc)
            options[k]=cand
            tests[k]=dict(query=q,candidates=[dict(global_row_col=[p[0]+self.r0,p[1]+self.c0],distance_km=round(km(q,self.point(p)),9),acc=int(self.a[p])) for p in cand],single_chain=chain)
        base["queries"]=tests
        if not options["primary"] or not all(t["single_chain"] for t in tests.values()):
            return base|dict(disposition="abstain_no_unique_candidate_chain")
        root=options["primary"][0]
        dests={k:l[0] for k,l in options.items() if l}
        if len(options["primary"])>1: dests["alternative"]=options["primary"][1]
        for k,p in dests.items():
            if p not in masks:masks[p]=self.upstream(p)
            summaries[k]=self.summary(p,masks[p])
            summaries[k]["offset_to_bridge_km"]=round(km(BRIDGE,self.point(p)),9)
            summaries[k]["jaccard_vs_primary"]=round(len(masks[p]&masks[root])/len(masks[p]|masks[root]),12)
        complete=base["anchor_mask"]["verified"] and all(v["verified"] for v in summaries.values())
        vals=[s["area_km2"] for s in summaries.values()]
        return base|dict(disposition="geometry_pass" if complete else "incomplete_crop_or_count",
             outlets=summaries,area_range_km2=[min(vals),max(vals)])

if __name__=="__main__":
    paths=[Path(p) for p in argv[1:3]]
    d,g=open_pair(paths)
    first=Crop(d,g,0).execute()
    result={"attempts":[first]}
    if first["disposition"]=="incomplete_crop_or_count":
        result["attempts"].append(Crop(d,g,.50).execute())
    status=result["attempts"][-1]["disposition"]
    result["final_status"]=status if status!="incomplete_crop_or_count" else "abstain_incomplete_after_retry"
    Path(argv[3]).write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
