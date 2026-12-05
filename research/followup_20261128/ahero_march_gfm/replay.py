"""Extract native, aligned raster clips and classify a fixed geographic sample."""
from collections import Counter
from hashlib import sha256
from math import asin, cos, floor, radians, sin, sqrt
from pathlib import Path
import json
import sys
from osgeo import gdal, osr

KEYS=("ensemble_flood_extent","exclusion_mask","reference_water_mask")
BRIDGE=(34.920925,-0.172314)
WITNESS=(34.92719852060074,-0.1643143905329018)
RADII=(50,100,250,500,1250)
ID="ENSEMBLE_FLOOD_20260321T155635_VV_AF020M_E069N048T3"
gdal.UseExceptions()
mode=sys.argv[1]
assert mode in ("extract","replay")
item=json.loads(Path("item.json").read_bytes())
p=item["properties"]
assert item["id"]==ID and p["gsd"]==20 and p["processing:version"]=="v4.1.0"
native=osr.SpatialReference(wkt=p["proj:wkt2"])
native.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
wgs=osr.SpatialReference()
wgs.ImportFromEPSG(4326)
wgs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
proj=osr.CoordinateTransformation(wgs,native)
unproj=osr.CoordinateTransformation(native,wgs)
global_gt=(6900000.,20.,0.,5100000.,0.,-20.)

def at(pt,gt):
    xy=proj.TransformPoint(*pt)[:2]
    return tuple(map(floor,gdal.ApplyGeoTransform(gdal.InvGeoTransform(gt),*xy)))

cx,cy=at(BRIDGE,global_gt)
window=(cx-67,cy-67,135,135)
assert all(i>=0 for i in window[:2])

def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()
def verify(file):
    for line in Path(file).read_text().splitlines():
        digest,path=line.split("  ",1)
        assert sha(path)==digest,path

if mode=="extract":
    verify("FULL_SHA256SUMS")
    for k in KEYS:
        ds=gdal.Open(k+".tif")
        assert (ds.RasterXSize,ds.RasterYSize)==(15000,15000)
        assert ds.GetGeoTransform()==global_gt and native.IsSame(ds.GetSpatialRef())
        assert ds.GetRasterBand(1).GetNoDataValue()==255
        clipped=gdal.Translate("clip-"+k+".tif",ds,srcWin=window,creationOptions=["COMPRESS=DEFLATE"])
        data=ds.GetRasterBand(1).ReadRaster(*window)
        assert clipped.GetRasterBand(1).ReadRaster()==data
        clipped=None
else:
    verify("CLIP_SHA256SUMS")

layers=[gdal.Open("clip-"+k+".tif") for k in KEYS]
x0,y0,nx,ny=window
gt=(global_gt[0]+20*x0,20.,0.,global_gt[3]-20*y0,0.,-20.)
for ds in layers:
    assert (ds.RasterXSize,ds.RasterYSize)==(nx,ny)
    assert ds.GetGeoTransform()==gt and native.IsSame(ds.GetSpatialRef())
    assert ds.GetRasterBand(1).GetNoDataValue()==255
arr=[ds.GetRasterBand(1).ReadRaster() for ds in layers]
assert all(set(a)<={0,1,255} for a in arr)

def tuple_at(x,y):
    return tuple(a[y*nx+x] for a in arr)
def state(f,e,w):
    if 255 in (f,e,w):return "nodata"
    if e:return "excluded"
    if w:return "reference_water"
    return "flood_detected" if f else "observed_no_detection"
def distance(pt,q):
    lon,lat=pt; lon2,lat2=q
    h=sin(radians(lat2-lat)/2)**2+cos(radians(lat))*cos(radians(lat2))*sin(radians(lon2-lon)/2)**2
    return 2*6371008.8*asin(sqrt(h))
def centre(x,y):
    return unproj.TransformPoint(*gdal.ApplyGeoTransform(gt,x+0.5,y+0.5))[:2]

result={"item":ID,"clock":{k:p[k] for k in ("datetime","processing:datetime","created")},
        "window":list(window),"samples":{},"buffer_counts":{}}
for name,pt in [("bridge_sample",BRIDGE),("secondary_witness",WITNESS)]:
    x,y=at(pt,gt)
    vals=tuple_at(x,y)
    result["samples"][name]={"lon_lat":pt,"source_pixel":[x+x0,y+y0],"raw_values":vals,"state":state(*vals)}
result["point_separation_m"]=round(distance(BRIDGE,WITNESS),2)
counts={r:Counter() for r in RADII}
nearest=[]
for y in range(ny):
    for x in range(nx):
        dist=distance(BRIDGE,centre(x,y))
        if x in (0,nx-1) or y in (0,ny-1): assert dist>max(RADII)
        cls=state(*tuple_at(x,y))
        for r in RADII:
            if dist<=r:counts[r][cls]+=1
        if dist<=max(RADII) and cls=="flood_detected": nearest.append((dist,x+x0,y+y0))
for r,c in counts.items():
    result["buffer_counts"][str(r)]=dict(c)
result["nearest_valid_flood_pixel_in_1250m"]=None
if nearest:
    dist,x,y=min(nearest)
    result["nearest_valid_flood_pixel_in_1250m"]={"m_to_center":round(dist,2),"source_pixel":[x,y]}
print(json.dumps(result,sort_keys=True))
