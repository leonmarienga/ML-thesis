"""Build outcome-blind storm footprints from the locked roster and GSHHG polygons."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
import json
import math
from pathlib import Path
from osgeo import gdal, ogr, osr
from inventory import ROSTER_SHA, LOCK_SHA

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def crs(code):
    s=osr.SpatialReference()
    s.ImportFromEPSG(code)
    s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return s

def centers(cx, cy):
    for j in range(math.floor((cy-50000)/2000), math.ceil((cy+50000)/2000)):
        y = (j+.5)*2000
        for i in range(math.floor((cx-50000)/2000), math.ceil((cx+50000)/2000)):
            x = (i+.5)*2000
            if (x-cx)**2+(y-cy)**2 <= 50000**2:
                yield i,j,x,y

def classify_shapes(shape_lists, x, y):
    p=ogr.Geometry(ogr.wkbPoint)
    p.AddPoint_2D(x,y)
    depth=0
    for level,geoms in enumerate(shape_lists,1):
        for geom,b in geoms:
            if not (b[0]<=x<=b[1] and b[2]<=y<=b[3]) or not geom.Intersects(p):
                continue
            if not geom.Contains(p):
                return None
            depth=level
    return depth % 2 == 1

def main():
    p=ArgumentParser(description=__doc__)
    for name in ("mask","receipt","output"):p.add_argument(name,type=Path)
    a=p.parse_args()
    gdal.UseExceptions()
    mask=json.loads(a.receipt.read_text())
    for name,meta in mask["input_files"].items():
        b=(a.mask/name).read_bytes()
        need(len(b)==meta["bytes"] and sha256(b).hexdigest()==meta["sha256"], "Coastline checksum mismatch")
    base=Path(__file__).resolve().parent
    roster=(base/"roster.csv").read_bytes()
    need(sha256(roster).hexdigest()==ROSTER_SHA and sha256((base/"PROTOCOL.md").read_bytes()).hexdigest()==LOCK_SHA,
         "Cohort lock mismatch")
    wgs,equal=map(crs,[4326,5070])
    forward=osr.CoordinateTransformation(wgs,equal)
    back=osr.CoordinateTransformation(equal,wgs)
    dbs=[ogr.Open(str(a.mask/f"GSHHS_i_L{i}.shp"),0) for i in range(1,5)]
    need(all(x is not None for x in dbs),"Missing shape data")
    a.output.mkdir()
    receipt=[]
    for row in csv.DictReader(roster.decode().splitlines()):
        cx,cy,_=forward.TransformPoint(float(row["longitude"]),float(row["latitude"]))
        grid=list(centers(cx,cy))
        ll=[back.TransformPoint(x,y)[:2] for _,_,x,y in grid]
        lons,lats=zip(*ll)
        levels=[]
        for db in dbs:
            layer=db.GetLayer()
            proj=layer.GetSpatialRef()
            need(proj is None or proj.IsSameGeogCS(wgs)==1,"Unexpected shapefile CRS")
            layer.SetSpatialFilterRect(min(lons),min(lats),max(lons),max(lats))
            layer.ResetReading()
            shapes=[]
            for feature in layer:
                geom=feature.GetGeometryRef().Clone()
                shapes.append((geom,geom.GetEnvelope()))
            levels.append(shapes)
        flags=[classify_shapes(levels,lon,lat) for lon,lat in ll]
        file=a.output/(row["case_id"]+".csv")
        with file.open("w",newline="") as out:
            writer=csv.writer(out,lineterminator="\n")
            writer.writerow(["i","j","x_5070","y_5070"])
            writer.writerows((i,j,int(x),int(y)) for (i,j,x,y),keep in zip(grid,flags) if keep is True)
        out=file.read_bytes()
        n=flags.count(True)
        receipt.append({"case_id":row["case_id"],"disk_centers":len(grid),"GSHHG_land_centers":n,
                        "boundary_ties":flags.count(None),"land_gate":n>=300,"csv_sha256":sha256(out).hexdigest()})
    print(json.dumps({"scope":"Deterministic land support, no rainfall accessed",
                      "GDAL":gdal.VersionInfo("RELEASE_NAME"),
                      "PROJ":".".join(str(x) for x in (osr.GetPROJVersionMajor(),osr.GetPROJVersionMinor(),osr.GetPROJVersionMicro())),
                      "shoreline_receipt_sha256":sha256(a.receipt.read_bytes()).hexdigest(),"cases":receipt},
                     indent=2,sort_keys=True))
if __name__=="__main__":
    main()
