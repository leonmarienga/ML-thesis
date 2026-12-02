"""Verify indexed gauge point and whole-catchment geometry only, using GDAL/OGR."""
from hashlib import sha256
from math import fsum, hypot
from pathlib import Path
import json

from osgeo import gdal, ogr, osr

P={
 "feature.json":"d84046d54124ce9adf137ac96c71772200330a4b748d0bf6a8ee617f1d210b39",
 "whole.json":"11a4daab20e523e8d49c28cd5d0551b11ab57cae0a97918f7e5f348740bf817c",
 "split-retry.json":"a5076b4eb4c6b2c9a7982a32cdca3cbb9e5a1c87a22e96c2da4fcda2099d7bbc",
}
d=Path(__file__).resolve().parent
def require(x,s):
    if not x: raise ValueError(s)
def read(n):
    b=(d/n).read_bytes()
    require(sha256(b).hexdigest()==P[n],n+" byte identity")
    return json.loads(b)
def feature(n,gt):
    data=read(n)
    result,=data["features"]
    require(data["type"]=="FeatureCollection" and result["geometry"]["type"]==gt, n+" geometry type")
    return result
def geometry(obj):
    return ogr.CreateGeometryFromJson(json.dumps(obj["geometry"]))
def sr(epsg=None,proj=None):
    s=osr.SpatialReference()
    require((s.ImportFromEPSG(epsg) if epsg else s.ImportFromProj4(proj))==0,"CRS")
    s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return s
def projected(original, crs):
    g=original.Clone()
    require(g.Transform(osr.CoordinateTransformation(sr(4326),crs))==0,"reprojection")
    return g
def ring_area(r):
    p=r.GetPoints()
    require(p[0]==p[-1],"ring closure")
    a,b=p[0][:2]
    return abs(fsum((x[0]-a)*(y[1]-b)-(y[0]-a)*(x[1]-b) for x,y in zip(p,p[1:])))/2

osr.UseExceptions()
require(sha256((d/"PROTOCOL.md").read_bytes()).hexdigest()=="1f65c7c726c1ef13106095f0b582f72b3b3f643ca1d01222ae669c9343aae0c3","protocol drift")
loc=feature("feature.json","Point")
require(loc["properties"]["identifier"]=="USGS-04288000" and loc["properties"]["comid"]==4577590,"gage or COMID")
g=geometry(feature("whole.json","Polygon"))
require(g.IsValid() and not g.IsEmpty(),"invalid lon/lat polygon")
index=geometry(loc)
gauge=ogr.CreateGeometryFromWkt("POINT (-72.742616335986 44.2772802069541)")
crs=sr(5070)
whole_aea=projected(g,crs)
require(whole_aea.IsValid(),"invalid projected polygon")
x,y=projected(index,crs).GetPoint()[:2]
x0,y0=projected(gauge,crs).GetPoint()[:2]
area=whole_aea.GetArea()
shoelace=ring_area(whole_aea.GetGeometryRef(0))-sum(ring_area(whole_aea.GetGeometryRef(i)) for i in range(1,whole_aea.GetGeometryCount()))
require(abs(area-shoelace)<.0001,"OGR and direct polygon-edge arithmetic disagree")
local=sr(proj="+proj=laea +lat_0=44.27728 +lon_0=-72.74262 +ellps=GRS80 +units=m +no_defs")
area_local=projected(g,local).GetArea()
require(abs(area-area_local)/area<0.00001,"two equal-area projections disagree")
dist=hypot(x-x0,y-y0)
sqmi=area/(1609.344**2)
require(dist<1 and abs(sqmi/139-1)<=.03,"gauge match or drainage area gate")
problem=read("split-retry.json")
require(problem["status"]==502 and problem["upstream_status"]==400,"split response changed")
print(json.dumps(dict(gage="USGS-04288000",comid=4577590,network_measure=loc["properties"]["measure"],
      polygon_valid=True,source_vertices=sum(g.GetGeometryRef(i).GetPointCount() for i in range(g.GetGeometryCount())),
      gdal_version=gdal.VersionInfo("--version"),whole_km2=round(area/1e6,6),whole_square_miles=round(sqmi,6),
      absolute_difference_pct_of_139=round(abs(sqmi/139-1)*100,6),index_to_published_position_m=round(dist,5),
      index_inside_whole_polygon=whole_aea.Contains(projected(index,crs)),
      index_to_whole_boundary_m=round(whole_aea.Boundary().Distance(projected(index,crs)),3),
      square_metres_ogr_vs_ring_delta=round(abs(area-shoelace),9),
      square_metres_epsg5070_vs_local_equal_area_delta=round(abs(area-area_local),6),
      exact_split_available=False,split_status=502,split_upstream_status=400,
      scope="Current whole-catchment candidate, not an accepted exact outlet mask or regulation proof."),
      indent=2,sort_keys=True))
