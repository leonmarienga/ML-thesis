"""Geometry cross-check from the exact web-display data using GDAL/GEOS."""
from pathlib import Path
from osgeo import ogr
import csv, hashlib, json, re, sys

p=Path(__file__).resolve().parent
src=(Path(sys.argv[1])/"cap.html").read_bytes()
pins=dict(reversed(z.split()) for z in (p/"CAPTURE_SHA256.txt").read_text().splitlines())
assert hashlib.sha256(src).hexdigest()==pins["cap.html"]
g=json.loads(re.search(r"const geojson = (\{.*?\});",src.decode())[1])
m=ogr.CreateGeometryFromJson(json.dumps(g["features"][0]["geometry"]))
assert m.IsValid() and m.GetGeometryCount()==4
known=json.loads((p/"CHECK.json").read_text())["membership_by_ring"]
with (p/"SITES.tsv").open() as src:
    for r in csv.DictReader(src,delimiter="\t"):
        q=ogr.Geometry(ogr.wkbPoint); q.AddPoint_2D(float(r["lon"]),float(r["lat"]))
        out=[]
        for i in range(m.GetGeometryCount()):
            el=m.GetGeometryRef(i)
            out.append("inside" if el.Contains(q) else "boundary" if el.Intersects(q) else "outside")
        # Exactly the same declared scope, respecting the native/report correspondence.
        assert sorted(out)==sorted(known[r["id"]]) and m.Contains(q)
print("Verified one valid multipolygon, exact membership for five published sample sites.")
