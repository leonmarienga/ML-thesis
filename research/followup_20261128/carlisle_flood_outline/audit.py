from decimal import Decimal
from hashlib import sha256
import json
from math import fsum
from pathlib import Path
from osgeo import ogr,osr,gdal
for module in (ogr,osr,gdal): module.UseExceptions()

HASH="356d00ca9f1a69b5f52782c80348816ace797fe305c0fa3253a53cd8c48139f0"
BBOX_HASH="64dca9e21e5fbb5243e1571471bdcd5f71db0af4a01b85b0ec0d43c8b3089e10"
ID="Recorded_Flood_Outlines.26355"

def exact(path,exp):
    d=path.read_bytes()
    assert sha256(d).hexdigest()==exp,path.name
    return json.loads(d)
def fmt(n):return f"{n:.6f}"
def metre_geometry(shape):
    layer=ogr.CreateGeometryFromJson(json.dumps(shape,separators=(",",":")))
    assert layer is not None and layer.IsValid() and not layer.IsEmpty()
    lon,proj=osr.SpatialReference(),osr.SpatialReference()
    assert lon.ImportFromEPSG(4326)==proj.ImportFromEPSG(27700)==0
    for s in (lon,proj):s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    assert layer.Transform(osr.CoordinateTransformation(lon,proj))==0
    assert layer.IsValid()
    return layer
def shoelace(ring):
    pts=[(x,y) for x,y,*_ in ring.GetPoints()]
    assert pts[0]==pts[-1]
    ox,oy=pts[0]
    pts=[(Decimal(str(x))-Decimal(str(ox)),Decimal(str(y))-Decimal(str(oy))) for x,y in pts]
    return abs(sum(x*w-z*y for (x,y),(z,w) in zip(pts,pts[1:])))/2
def run():
    target=json.loads(Path("target.geojson").read_text())
    assert sha256(Path("target.geojson").read_bytes()).hexdigest()==HASH
    assert target["numberReturned"]==target["numberMatched"]==1
    assert target["crs"]["properties"]["name"]=="urn:ogc:def:crs:EPSG::4326"
    f,=target["features"]
    props=f["properties"]
    assert f["id"]==ID and f["geometry"]["type"]=="MultiPolygon"
    assert (props["rec_out_id"],props["rec_grp_id"],props["name"])==(4078182,4175,"Carlisle (including Crosby-on-Eden) 05_12_2015")
    assert props["data_src"]=="Survey" and props["data_prov"]=="Environment Agency" and props["data_qual"]=="Good"
    layer=metre_geometry(f["geometry"])
    areas=[]; direct=[]
    rings=0
    for p in layer:
        areas.append(p.GetArea())
        rr=[shoelace(r) for r in p]
        direct.append(rr[0]-sum(rr[1:]))
        rings+=len(rr)-1
    area=layer.GetArea()
    err=max(abs(area-fsum(areas)),abs(area-float(sum(direct))))
    assert err<.0001
    bounds=layer.GetEnvelope()
    # The bbox response is optional for single-feature reproducibility, not an independent observation.
    if Path("bbox.geojson").exists():
        q=exact(Path("bbox.geojson"),BBOX_HASH)
        assert q["numberMatched"]==q["numberReturned"]==len(q["features"])==33
        check,=[x for x in q["features"] if x["id"]==ID]
        assert check["properties"]==props and check["geometry"]==f["geometry"]
    return {"feature_id":ID,"outline_id":4078182,"group_id":4175,"data_field_attributes":props,
        "delivered_coordinate_reference":"EPSG:4326 traditional longitude/latitude",
        "area_epsg":27700,"shape_valid_in_both_crs":True,
        "whole_source_feature_area_m2":fmt(area),"polygon_components":len(areas),"interior_rings":rings,
        "component_areas_m2":[fmt(i) for i in sorted(areas,reverse=True)],
        "projected_bounds_minx_maxx_miny_maxy":[fmt(x) for x in bounds],
        "projected_area_method_crosscheck_m2":fmt(err),
        "server_snapshot_date":target["timeStamp"],"bbox_response_sha256":BBOX_HASH,
        "target_response_sha256":HASH,"gdal_version":gdal.VersionInfo("RELEASE_NAME")}
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
