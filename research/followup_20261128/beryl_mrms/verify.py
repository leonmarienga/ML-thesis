"""Verify two exact MRMS archive copies without decoding any grid value."""
from datetime import datetime, timezone, timedelta
from hashlib import sha256
from pathlib import Path
import gzip
import json
import subprocess
import sys
import tempfile

PIN = "a6261113e0ea463835379709e8745f4258b4b63a4e778927d51af44947058155"
LOCK = "49f9aff772716f50175ad7955e094928ad8ba9d3362ca4106f16ab6eeeaca63d"
NATIVE = "d6cdc74f56db0488f352928dd0ed7b16bcec5bce61b97a6bb86b7080c5942909"
END = datetime(2024,7,11,12,tzinfo=timezone.utc)
CAP = 5_000_000

def require(x, why):
    if not x:
        raise ValueError(why)

def u(b):
    return int.from_bytes(b,"big")

def unpack(path):
    b = path.read_bytes()
    require(len(b)==4_123_690 and sha256(b).hexdigest()==PIN,"unexpected compressed object")
    with gzip.open(path,"rb") as stream:
        native=stream.read(CAP+1)
    require(len(native)<=CAP and sha256(native).hexdigest()==NATIVE,"native bytes changed")
    return native

def parse(b):
    require(b[:4]==b"GRIB" and b[6:8]==bytes([209,2]) and u(b[8:16])==len(b)
            and b[-4:]==b"7777","wrong GRIB, discipline, length or terminator")
    sections={}
    j=16
    for tag in (1,3,4,5,6,7):
        width=u(b[j:j+4])
        require(5<=width<=len(b)-4-j and b[j+4]==tag,"section structure")
        sections[tag]=b[j:j+width]
        j+=width
    require(j==len(b)-4,"trailing bytes")
    ids,g,p,bm=(sections[tag] for tag in (1,3,4,6))
    require(len(ids)==21 and u(ids[5:7])==161 and ids[10:12]==bytes([1,3]),"center/table/observation-time identification")
    ref=datetime(u(ids[12:14]),*ids[14:19],tzinfo=timezone.utc)
    require(ref==END,"wrong native valid endpoint")
    require(len(p)==34 and u(p[7:9])==0 and p[9:11]==bytes([6,41])
            and u(p[18:22])==0,"wrong product identity, point-in-time template or offset")
    nx,ny=u(g[30:34]),u(g[34:38])
    require(u(g[12:14])==0 and (nx,ny)==(7000,3500) and u(g[6:10])==nx*ny,"unexpected grid")
    require(len(bm)==6 and bm[5]==255,"unexpected bitmap status")
    return dict(discipline=209,category=6,parameter=41,center=161,product_status_code=ids[19],
                point_in_time_template=0,native_encoded_interval=None,
                product_defined_window=[(ref-timedelta(hours=24)).isoformat(),ref.isoformat()],
                reference_time_significance=ids[11],native_endpoint=ref.isoformat(),
                native_time_offset=u(p[18:22]),native_time_unit_code=p[17],
                grid_template=0,dimensions=[nx,ny],grid_section_sha256=sha256(g).hexdigest(),
                bitmap_indicator=bm[5],section_1_hex=ids.hex(),section_4_hex=p.hex())

def main(args):
    require(sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest()==LOCK,"scope changed")
    noaa,iem=(unpack(Path(p)) for p in args)
    require(noaa==iem,"native archive copies differ")
    r=parse(noaa)
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/"noaa.grb2"
        f.write_bytes(noaa)
        g=json.loads(subprocess.check_output(["gdalinfo","-json",str(f)]))
        band,=g["bands"]
        m=band["metadata"][""]
        require(g["size"]==r["dimensions"] and m["GRIB_DISCIPLINE"]=="209"
                and m["GRIB_PDS_PDTN"]=="0" and m["GRIB_VALID_TIME"]==str(int(END.timestamp()))
                and m["GRIB_ELEMENT"]=="MultiSensor_QPE_24H_Pass2" and m["GRIB_UNIT"]=="[mm]",
                "independent metadata decoder mismatch")
    out={"compressed_sha256":PIN,"native_sha256":NATIVE,"native":r,
         "archive_copies_identical":True,
         "gdal":{"affine":g["geoTransform"],"crs_sha256":sha256(g["coordinateSystem"]["wkt"].encode()).hexdigest(),
                 "version":subprocess.check_output(["gdalinfo","--version"],text=True).strip(),
                 "comment":m["GRIB_COMMENT"],"time_epoch_s":int(m["GRIB_VALID_TIME"])},
         "admission":"Retrospective identity and product-defined duration only; no native interval, input completeness or release clock.",
         "rainfall_values_used":False}
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=="__main__":
    main(sys.argv[1:])
