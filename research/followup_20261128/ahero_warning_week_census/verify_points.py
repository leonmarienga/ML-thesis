"""Independently compare exact coordinates against GDAL CLI readouts."""
import csv, gzip,json,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
from tempfile import TemporaryDirectory

a,b=[json.loads(gzip.decompress(Path(f).read_bytes())) for f in ("CATALOG.json.gz","BRIDGE_QUERY.json.gz")]
ids=lambda obj:{o["id"] for o in obj["features"]}
assert ids(a)==ids(b) and len(ids(a))==6
rows={x["scene"]:x for x in csv.DictReader(open("RESULTS.csv"))}
samples=[("bridge","34.920925","-0.172314","point_raw"),("witness","34.92719852060074","-0.1643143905329018","witness_raw")]
with TemporaryDirectory() as d:
    for ident,r in sorted(rows.items()):
        for name,x,y,column in samples:
            nums=[]
            for k in ("ensemble_flood_extent","exclusion_mask","reference_water_mask"):
                f=f"full/{ident}-{k}.tif"
                g=ET.fromstring(subprocess.check_output(["gdallocationinfo","-xml","-wgs84",f,x,y]))
                c,l=(int(g.attrib[q]) for q in ("pixel","line"))
                assert (c,l)==((11052,2555) if name=="bridge" else (11087,2510))
                v=g.findtext(".//Value")
                if v is None:
                    # CLI suppresses nodata values in its report. Read the
                    # single byte from an extracted native pixel instead.
                    im=Path(d)/"cell.bin"
                    subprocess.run(["gdal_translate","-q","-srcwin",str(c),str(l),"1","1",
                                    "-of","ENVI",f,str(im)],check=True)
                    vv=im.read_bytes()
                    header=im.with_suffix(".hdr").read_text()
                    assert all(q in header for q in ("samples = 1","lines   = 1","header offset = 0","data ignore value = 255"))
                    assert vv[0]==255
                    v=str(vv[0])
                nums.append(v)
            tup="/".join(nums)
            assert tup==r[column],(ident,name,tup)
            print(ident,name,tup,sep="\t")
print("12 full-raster sample tuples and both six-ID queries agree.")
