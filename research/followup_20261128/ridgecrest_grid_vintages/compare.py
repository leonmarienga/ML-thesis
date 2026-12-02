"""Paired US Ridgecrest grid-vintage diagnostic, standard library only."""
from bisect import bisect_right
from fractions import Fraction as F
from hashlib import sha256
from math import isfinite
from pathlib import Path
from xml.etree import ElementTree as ET
import json,sys

FAMILY="https://earthquake.usgs.gov/product/shakemap/ci38457511/us"
NS="{http://earthquake.usgs.gov/eqcenter/shakemap}"
PROBES=(("-117.81","35.79"),("-117.67","35.62"),("-118.00","35.00"),("-118.24","34.05"))
LOCK="6693967f694411985c4e6cb4bf4d2d5c4c4d1f4c7e6c08fa4d23497965a90294"
PINS={
  "1562383521738":(1,12519003,"304873382b02e2861e0757b6d80c07c361581b4902072be32d28eed910083f0c",
                  4486,"854ba12e53085050f63cde692c19c8a2bb45601fe13c54e2ae24ccef2cc6be02"),
  "1562426166559":(5,22354162,"bc412154745d00442bb9ad0ffbfdfd3e168acbf28646183d1a88d96f711fe063",
                  4742,"ab73a79d57717b221f3031015f4f60ccf4f8c7fd9e2f2a2cc98b0de7a5f7597a"),
}
def require(x,msg):
    if not x: raise ValueError(msg)
def get(d,t,suffix,n,hash):
    b=(d/f"{t}-{suffix}").read_bytes()
    require(len(b)==n and sha256(b).hexdigest()==hash,"archive bytes changed: "+suffix)
    return b
def bracket(axis,x):
    require(axis[0]<=x<=axis[-1],"outside")
    i=min(bisect_right(axis,x)-1,len(axis)-2)
    return i,i+1
def estimate(t,gr,p):
    x,y=map(F,p)
    xs,ys,lines=gr
    if not(xs[0]<=x<=xs[-1] and ys[0]<=y<=ys[-1]):
        return {"probe":list(p),"status":"outside"}
    i,j=bracket(xs,x);k,l=bracket(ys,y)
    wx=(x-xs[i])/(xs[j]-xs[i]);wy=(y-ys[k])/(ys[l]-ys[k])
    cells=[]
    for a,b,w in ((i,k,(1-wx)*(1-wy)),(j,k,wx*(1-wy)),(i,l,(1-wx)*wy),(j,l,wx*wy)):
        q=lines[len(ys)-1-b][a]
        cells.append({"longitude":q[0],"latitude":q[1],"mmi":q[2],"pga_pct_g":q[3],"weight":str(w)})
    def calc(key):
        return str(sum(F(r[key])*F(r["weight"]) for r in cells))
    nearest=min(range(4),key=lambda a:(abs(F(cells[a]["longitude"])-x)**2+abs(F(cells[a]["latitude"])-y)**2,a))
    return {"probe":list(p),"status":"paired_support","corners":cells,"nearest_corner_index":nearest,
            "bilinear_mmi":calc("mmi"),"bilinear_pga_pct_g":calc("pga_pct_g")}

def parse(d,t):
    v,n,a,m,b=PINS[t]
    raw=get(d,t,"grid.xml",n,a)
    require(b"<!DOCTYPE" not in raw and b"<!ENTITY" not in raw,"unexpected XML declaration")
    root=ET.fromstring(raw)
    event=root.find(NS+"event").attrib
    hdr=root.attrib
    spec=root.find(NS+"grid_specification").attrib
    info=json.loads(get(d,t,"info.json",m,b))
    imap=info["output"]["map_information"]
    inevent=info["input"]["event_information"]
    iver=info["processing"]["shakemap_versions"]
    require(hdr["event_id"]==hdr["shakemap_id"]==event["event_id"]==inevent["event_id"]==inevent["productcode"]=="ci38457511"
         and hdr["shakemap_originator"]==inevent["productsource"]=="us"
         and int(hdr["shakemap_version"])==iver["map_version"]==v
         and hdr["shakemap_event_type"]==inevent["event_type"]=="ACTUAL", "identity or edition mismatch")
    require(all(inevent[key]==event[key] for key in ("intensity_observations","seismic_stations","depth")),"metadata mismatch")
    fields=[(int(x.attrib["index"]),x.attrib["name"],x.attrib["units"]) for x in root.findall(NS+"grid_field")]
    require(fields[:4]==[(1,"LON","dd"),(2,"LAT","dd"),(3,"MMI","intensity"),(4,"PGA","%g")],"coordinate or units")
    nx,ny=(int(spec["nlon"]),int(spec["nlat"]))
    require(nx==int(imap["grid_points"]["longitude"]) and ny==int(imap["grid_points"]["latitude"]),"grid-info mismatch")
    allrows=root.find(NS+"grid_data").text.strip().splitlines()
    require(len(allrows)==nx*ny,"invalid row count")
    firsts=[q.split()[0] for q in allrows[:nx]]
    descent=[allrows[k].split()[1] for k in range(0,nx*ny,nx)]
    xs,ys=[F(x) for x in firsts],[F(x) for x in reversed(descent)]
    require(all(p<q for p,q in zip(xs,xs[1:])) and all(p<q for p,q in zip(ys,ys[1:])),"grid order")
    require([xs[0],ys[0],xs[-1],ys[-1]]==[F(spec[k]) for k in ("lon_min","lat_min","lon_max","lat_max")],"array extent")
    require(all(abs(float(q-p)-float(imap["grid_spacing"][key]))<=0.00011 for axis,key in ((xs,"longitude"),(ys,"latitude")) for p,q in zip(axis,axis[1:])),"grid spacing")
    ordered=[]
    for i,line in enumerate(allrows):
        q=line.split()
        require(len(q)==len(fields) and q[:2]==[firsts[i%nx],descent[i//nx]],"nonrectangular grid or coordinate mismatch")
        mm,pga=map(float,q[2:4])
        require(isfinite(mm) and isfinite(pga) and 0<=mm<=12 and pga>=0,"invalid MMI or PGA")
        ordered.append(q[:4])
    return {"version":v,"grid_sha256":a,"info_sha256":b,"grid_bytes":n,"info_bytes":m,
       "url":f"{FAMILY}/{t}/download/","grid":spec,"node_count":len(allrows),
       "origin":{k:event[k] for k in ("event_timestamp","depth","point_source","intensity_observations","seismic_stations")},
       "metadata":{"xml_process":hdr["process_timestamp"],"info_process":iver["process_time"],"map_status":hdr["map_status"],
                   "gmpe_module":info["processing"]["ground_motion_modules"]["gmpe"]["module"],
                   "fault_ref":inevent["fault_ref"]},
       "samples":[estimate(t,(xs,ys,[ordered[k:k+nx] for k in range(0,len(ordered),nx)]),p) for p in PROBES]}

def main(d):
    require(sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest()==LOCK,"protocol changed")
    maps={t:parse(d,t) for t in PINS}
    early,late=(maps[t]["samples"] for t in PINS)
    rows=[]
    for a,b in zip(early,late,strict=True):
        r={"probe":a["probe"],"pair_available":a["status"]==b["status"]=="paired_support"}
        if r["pair_available"]:
            for k in ("mmi","pga_pct_g"):
                aa,bb=F(a["bilinear_"+k]),F(b["bilinear_"+k])
                r["delta_bilinear_"+k]=str(bb-aa)
                r["delta_nearest_"+k]=str(F(b["corners"][b["nearest_corner_index"]][k])-F(a["corners"][a["nearest_corner_index"]][k]))
        rows.append(r)
    print(json.dumps({"maps":maps,"paired":rows},indent=2,sort_keys=True))

if __name__=="__main__":
    main(Path(sys.argv[1]))
