import csv, json, math
from collections import Counter
from datetime import datetime
from pathlib import Path
from osgeo import gdal, ogr

gdal.UseExceptions()
def utc(t): return datetime.fromisoformat(t.replace("Z","+00:00"))

def scene(platform):
    rows=json.loads(Path(platform+".json").read_bytes())["value"]
    times=set()
    prod=[]
    for row in rows:
        attrs={x["Name"]:x["Value"] for x in row["Attributes"]}
        assert attrs["orbitDirection"]=="DESCENDING" and attrs["relativeOrbitNumber"]==6
        assert "VV" in attrs["polarisationChannels"].split("&")
        geom=ogr.CreateGeometryFromJson(json.dumps(row["GeoFootprint"]))
        times.add(tuple(row["ContentDate"][x] for x in ("Start","End")))
        prod.append({"name": row["Name"],"covers_approximate_station":bool(geom.Contains(pt))})
    assert len(times)==1 and all(x["covers_approximate_station"] for x in prod)
    return dict(sensing=next(iter(times)),products=sorted(prod,key=lambda v:v["name"]))

with open("stage.csv",newline="") as f:
    stage=[r for r in csv.DictReader(f) if r["station_name"]=="Garissa Tana Bridge"]
assert len({r["datetime"] for r in stage})==len(stage)
stage.sort(key=lambda x:utc(x["datetime"]))
lon,lat=float(stage[0]["lon"]),float(stage[0]["lat"])
assert len({(float(r["lon"]),float(r["lat"])) for r in stage})==1
pt=ogr.Geometry(ogr.wkbPoint);pt.AddPoint(lon,lat)
pre,post=scene("S1D"),scene("S1C")
start,end=map(utc,post["sensing"])
first=utc(stage[0]["datetime"])
with open("qc.csv",newline="") as f:
    q=[r for r in csv.DictReader(f) if r["station"].lower()=="garissa"]
qc_first_day=[r["action"] for r in q if r["source_message_time"][:10]==first.date().isoformat()]
assert not qc_first_day
raster=gdal.Open("flood.tif")
assert raster.GetSpatialRef().GetAuthorityCode(None)=="4326"
b=raster.GetRasterBand(1)
grid=raster.GetGeoTransform()
xf,yf=gdal.ApplyGeoTransform(gdal.InvGeoTransform(grid),lon,lat)
x,y=math.floor(xf),math.floor(yf)
counts={}
for r in (0,1,5,10):
    counts[f"{2*r+1}x{2*r+1}"]=dict(sorted(Counter(b.ReadAsArray(x-r,y-r,2*r+1,2*r+1).ravel().tolist()).items()))
print(json.dumps(dict(approximate_station_lonlat=[lon,lat],first_same_day_stage=[{k:r[k] for k in ("datetime","stage_m")} for r in stage if utc(r["datetime"]).date()==first.date()],
    garissa_rows=len(stage),garissa_qc_entries=len(q),garissa_qc_entries_matching_first_day_record_date=qc_first_day,
    candidate_scenes={"pre":pre,"post":post},
    first_reading_after_candidate_scene_start_seconds=(first-start).total_seconds(),
    first_reading_after_candidate_scene_end_seconds=(first-end).total_seconds(),
    eligible_before_candidate_sensing_start=sum(utc(r["datetime"])<=start for r in stage),
    raster=dict(size=[raster.RasterXSize,raster.RasterYSize],pixel_at_station=[x,y],
        grid=grid,nodata=b.GetNoDataValue(),mask_flags=b.GetMaskFlags(),square_counts=counts)),indent=2,sort_keys=True))
