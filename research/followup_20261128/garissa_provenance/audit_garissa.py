"""Audit known Garissa vector and metadata receipts without estimating exposure."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import struct
from zipfile import ZipFile
from osgeo import ogr, gdal

PINS={
 "road.zip":"b159878a08e285314c238a569b6aac040717491169ba06d6e5c56e91f31d6aae",
 "water.zip":"c4885f46c52fd57e886bdf33140afda3ba68cf57033e68e5e080c0a1a847fc0d",
 "buildings.zip":"cfdb54fd3b2d4fb9b8f88e97f98fa6c33a798748f0c5124947cf1c5ba86d26a5",
 "earthsearch-day.json":"9376b30157c51264e11203c3b83da9467f4cf51bc7a1e805ef52b4e0881cc644",
 "earthsearch.json":"e781cc852928005157e1299a4345f89795819952336c5a93e3222760df13f472",
}
root=Path(__file__).resolve().parent
ogr.UseExceptions()

def validate_sources():
    for fn,h in PINS.items():
        if sha256((root/fn).read_bytes()).hexdigest()!=h: raise ValueError(fn)

def dbf_dates(archive):
    with ZipFile(root/archive) as z:
        names=[v for v in z.namelist() if v.endswith(".dbf")]
        assert len(names)==1
        b=z.read(names[0])
    n,start,width=struct.unpack_from("<IHH",b,4)
    p,offset=32,1
    while b[p]!=13:
        name=b[p:p+11].split(b"\0",1)[0].decode()
        size=b[p+16]
        if name=="SensorDate":
            assert b[p+11:p+12]==b"D" and size==8
            return Counter(b[start+i*width+offset:start+i*width+offset+8].decode() for i in range(n))
        offset+=size
        p+=32
    raise ValueError("no SensorDate field")

def shp_road_bboxes():
    with ZipFile(root/"road.zip") as z:
        b=z.read(next(n for n in z.namelist() if n.endswith(".shp")))
    off=100
    result=[]
    while off<len(b):
        rec,n=struct.unpack_from(">II",b,off)
        assert struct.unpack_from("<I",b,off+8)[0]==3
        result.append(struct.unpack_from("<4d",b,off+12))
        assert rec==len(result)
        off+=8+2*n
    assert off==len(b)
    return result

def fmt(v): return [round(n,8) for n in v]
def envelope(v):
    xmin,xmax,ymin,ymax=v
    return xmin,ymin,xmax,ymax

def meets(a,b):
    return not (a[2]<b[0] or b[2]<a[0] or a[3]<b[1] or b[3]<a[1])
def combined(boxes):
    return fmt([min(x[0] for x in boxes),min(x[1] for x in boxes),max(x[2] for x in boxes),max(x[3] for x in boxes)])

def audit():
    validate_sources()
    datasets={k:ogr.Open("/vsizip/"+str(root/f"{k}.zip")) for k in ("road","water","buildings")}
    layers={k:d.GetLayer() for k,d in datasets.items()}
    for l in layers.values():
        assert l.GetSpatialRef().GetAuthorityCode(None)=="4326"
        assert l.GetSpatialRef().GetDataAxisToSRSAxisMapping()==[2,1]
    wf=layers["water"].GetFeature(0)
    water=wf.GetGeometryRef()
    env=envelope(water.GetEnvelope())
    gdal.PushErrorHandler("CPLQuietErrorHandler")
    try: water_valid=water.IsValid()
    finally: gdal.PopErrorHandler()
    candidate,far,zero=[],[],[]
    fb=shp_road_bboxes()
    for feat in layers["road"]:
        idx=feat.GetFID()
        geom=feat.GetGeometryRef()
        b=envelope(geom.GetEnvelope())
        assert max(abs(x-y) for x,y in zip(b,fb[idx]))<=1e-10
        (candidate if meets(env,b) else far).append(idx)
        if geom.Length()==0: zero.append(idx)
    local=layers["road"].GetFeature(63)
    assert len(fb)==64 and candidate==[63] and far==list(range(63))
    assert zero==[4,33,43]
    dates=Counter(f.GetField("SensorDate") for f in layers["buildings"])
    raw_dates=dbf_dates("buildings.zip")
    assert dates=={"0202/04/29":3440} and raw_dates=={"02020429":3440}
    assert not water_valid
    results=json.loads((root/"earthsearch-day.json").read_bytes())["features"]
    assert len(results)==1 and not json.loads((root/"earthsearch.json").read_bytes())["features"]
    j=results[0]; p=j["properties"]
    return dict(road=dict(features=64,water_bbox_overlap_fids=candidate,outside_fids=far,zero_length_fids=zero,
                      outside_envelope=combined([fb[i] for i in far]),local_envelope=fmt(fb[63]),
                      local_geometry=local.GetGeometryRef().GetGeometryName(),local_components=local.GetGeometryRef().GetGeometryCount()),
                buildings=dict(sensor_date_ogr=dict(dates),sensor_date_dbf=dict(raw_dates)),
                water=dict(features=layers["water"].GetFeatureCount(),envelope=fmt(env),valid=water_valid,
                           parts=water.GetGeometryCount(),attribute_area_m2=wf.GetField("Area_m2"),sensor_date=wf.GetField("Sensor_Dat")),
                sentinel=dict(query_day_item=j["id"],tile_sensing_datetime=p["datetime"],product_uri=p["s2:product_uri"],
                              datatake_id=p["s2:datatake_id"],tile_percent_cloud=p["eo:cloud_cover"],narrow_matches=0),
                sha256=PINS)

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
