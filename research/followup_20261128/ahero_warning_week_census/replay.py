"""Use a fixed EODC search and compare all slices without choosing by detection."""
import base64, csv, gzip, hashlib, json, math, re, sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from osgeo import gdal,osr

gdal.UseExceptions()
keys=("ensemble_flood_extent","exclusion_mask","reference_water_mask")
bridge=(34.920925,-0.172314)
witness=(34.92719852060074,-0.1643143905329018)
bbox=(34.909,-0.184,34.933,-0.160)
radii=(100,250,500,1250)
win=(10985,2488,135,135)
x0,y0,nx,ny=win
mode=sys.argv[1]
assert mode in ("extract","replay")

def sha(b): return hashlib.sha256(b).hexdigest()
def verify(fname):
    for line in Path(fname).read_text().splitlines():
        h,path=line.split("  ",1)
        assert sha(Path(path).read_bytes())==h,path
def load(path):
    return json.loads(Path(path).read_bytes())
def epoch(s): return datetime.fromisoformat(s)
if mode=="extract":
    verify("FULL_SHA256SUMS")
    catalogue=Path("search.json").read_bytes()
    Path("CATALOG.json.gz").write_bytes(gzip.compress(catalogue,mtime=0))
else:
    verify("REPLAY_SHA256SUMS")
    catalogue=gzip.decompress(Path("CATALOG.json.gz").read_bytes())
raw=json.loads(catalogue)
fs=sorted(raw["features"],key=lambda f: f["properties"]["datetime"])
assert raw["numberMatched"]==raw["numberReturned"]==len(fs)==6
assert not any(l["rel"]=="next" for l in raw["links"])
p0=fs[0]["properties"]
native=osr.SpatialReference(wkt=p0["proj:wkt2"]); native.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
wgs=osr.SpatialReference();wgs.ImportFromEPSG(4326);wgs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
project=osr.CoordinateTransformation(wgs,native)
back=osr.CoordinateTransformation(native,wgs)
fullgt=(6900000.,20.,0.,5100000.,0.,-20.)
clipgt=(6900000.+20*x0,20.,0.,5100000.-20*y0,0.,-20.)
def at(pt):
    xy=project.TransformPoint(*pt)[:2]
    x,y=map(math.floor,gdal.ApplyGeoTransform(gdal.InvGeoTransform(clipgt),*xy))
    assert 0<=x<nx and 0<=y<ny
    return y*nx+x

def centroid(x,y):
    return back.TransformPoint(*gdal.ApplyGeoTransform(clipgt,x+.5,y+.5))[:2]
def hav(a,b):
    ax,ay,bx,by=map(math.radians,(*a,*b))
    u=math.sin((ay-by)/2)**2+math.cos(ay)*math.cos(by)*math.sin((ax-bx)/2)**2
    return 2*6371008.8*math.asin(math.sqrt(u))
dist=[hav(bridge,centroid(x,y)) for y in range(ny) for x in range(nx)]
assert min(t for i,t in enumerate(dist) if i//nx in (0,ny-1) or i%nx in (0,nx-1))>max(radii)
lookup=("nodata","excluded","reference","valid_zero","valid_flood")
def ordinal(f,e,w):
    return 0 if 255 in (f,e,w) else 1 if e else 2 if w else 3+f

pixels={} if mode=="extract" else json.loads(gzip.decompress(Path("PIXELS.json.gz").read_bytes()))
out=csv.writer(sys.stdout,lineterminator="\n")
out.writerow(("scene","group","acquired","processed","created","point","point_raw","witness","witness_raw",
              "radius_m","nodata","excluded","reference","valid_zero","valid_flood"))
ids=set()
for f in fs:
    p=f["properties"]
    ident=f["id"].split("_")[2]
    ids.add(ident)
    assert p["proj:shape"]==[15000,15000] and p["proj:wkt2"]==p0["proj:wkt2"]
    assert p["gsd"]==20 and p["datetime"].replace("-","").replace(":","").removesuffix("Z")==ident
    assert epoch("2026-03-18T00:00:00Z")<=epoch(p["datetime"])<epoch("2026-03-25T00:00:00Z")
    assert epoch(p["datetime"])<epoch(p["processing:datetime"])<=epoch(p["created"])
    parent=p["parent"].split("_")
    group=parent[0]+":"+parent[6]
    if mode=="extract":
        pixels[ident]=dict()
        for k in keys:
            ds=gdal.Open("full/"+ident+"-"+k+".tif")
            assert ds.GetGeoTransform()==fullgt and native.IsSame(ds.GetSpatialRef())
            assert (ds.RasterXSize,ds.RasterYSize,ds.GetRasterBand(1).GetNoDataValue())==(15000,15000,255)
            b=ds.GetRasterBand(1).ReadRaster(*win)
            pixels[ident][k]=base64.b64encode(b).decode()
    assert pixels[ident].keys()==set(keys)
    arrays=[base64.b64decode(pixels[ident][k],validate=True) for k in keys]
    assert all(len(v)==nx*ny and set(v)<={0,1,255} for v in arrays)
    alltrip=list(zip(*arrays))
    assigned=[ordinal(*t) for t in alltrip]
    pnt,ws=at(bridge),at(witness)
    for r in radii:
        c=Counter(o for o,d in zip(assigned,dist) if d<=r)
        out.writerow([ident,group,p["datetime"],p["processing:datetime"],p["created"],
           lookup[assigned[pnt]],"/".join(map(str,alltrip[pnt])),lookup[assigned[ws]],"/".join(map(str,alltrip[ws])),
           r,*[c[i] for i in range(len(lookup))]])
assert len(ids)==6 and set(pixels)==ids
if mode=="extract":
    Path("PIXELS.json.gz").write_bytes(gzip.compress(json.dumps(pixels,sort_keys=True).encode(),mtime=0))
