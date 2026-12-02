"""Reconcile formal USGS StreamStats component coverage without using raster values."""
from hashlib import sha256
from pathlib import Path
import json
from osgeo import ogr, osr, gdal

D=Path(__file__).resolve().parent
P={
 "PROTOCOL.md":"ad2cbcd814581fb51b13cc7dbe6d7a056dfc79ecf78748c59ac9fba2abf55d46",
 "delineation.json":"1a640dfd68ced7181b15c55f7bf1acc199919324d2eb7f15ba3c0c5eb83c0262",
 "whole.json":"11a4daab20e523e8d49c28cd5d0551b11ab57cae0a97918f7e5f348740bf817c",
}
def require(ok, detail):
    if not ok:
        raise ValueError(detail)

def load(n,path):
    b=(path/n).read_bytes()
    require(sha256(b).hexdigest()==P[n], "unexpected input "+n)
    return b

def project(g):
    src,dst=osr.SpatialReference(),osr.SpatialReference()
    src.ImportFromEPSG(4326)
    dst.ImportFromEPSG(5070)
    for s in (src,dst):
        s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    require(g.Transform(osr.CoordinateTransformation(src,dst))==0,"transform")
    require(g.IsValid(),"invalid projected geometry")
    return g

def geom(f):
    return ogr.CreateGeometryFromJson(json.dumps(f["geometry"]))

def main(prior):
    osr.UseExceptions()
    load("PROTOCOL.md",D)
    got=json.loads(load("delineation.json",D))
    require(got["type"]=="FeatureCollection" and len(got["features"])==4,"feature collection")
    mapped={x["properties"]["scope"]:x for x in got["features"]}
    require(set(mapped)=={"pourpoint","split_catchment","adjoint_catchment","upstream_basin"},"named response parts")
    point=mapped["pourpoint"]["geometry"]
    require(point["type"]=="Point" and point["coordinates"]==[-72.742616335986,44.2772802069541],"point echo")
    pieces={}
    for key in ("split_catchment","adjoint_catchment","upstream_basin"):
        d=mapped[key]
        require(d["geometry"]["type"]=="Polygon","component type")
        if not d["geometry"]["coordinates"]:
            require(d["properties"]["Shape_Area"]==0,"empty scope nonzero claim")
        else:
            g=geom(d)
            require(g.IsValid() and not g.IsEmpty(),"invalid geometry")
            pieces[key]=project(g)
    require(set(pieces)=={"split_catchment"},"changed upstream contents")
    s=pieces["split_catchment"]
    f,=json.loads(load("whole.json",prior))["features"]
    w=project(geom(f))
    a,b=s.GetArea(),w.GetArea()
    common=s.Intersection(w).GetArea()
    s_only=s.Difference(w).GetArea()
    w_only=w.Difference(s).GetArea()
    require(abs(common+s_only-a)<.01 and abs(common+w_only-b)<.01,"area reconciliation")
    nominal=139*1609.344**2
    output=dict(provider="USGS StreamStats VT feature-only",gdal_version=gdal.VersionInfo("--version"),
      exact_input_echo=True,independent_snap_confirmed=False,area_epsg=5070,
      split_catchment_m2=round(a,6),adjoint_catchment_empty=True,upstream_basin_empty=True,
      split_provider_area_native_units=mapped["split_catchment"]["properties"]["Shape_Area"],
      nldi_whole_m2=round(b,6),intersection_m2=round(common,6),
      streamstats_only_m2=round(s_only,6),nldi_only_m2=round(w_only,6),
      streamstats_pct_nwis_area=round(100*a/nominal,6),area_within_3pct=abs(a/nominal-1)<=.03,
      contributes_above_gage_verified=False,
      scope="Delineation geometry only. Exact StreamStats candidate rejected.")
    require(not output["area_within_3pct"],"unexpected admitted area")
    print(json.dumps(output,indent=2,sort_keys=True))

if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
