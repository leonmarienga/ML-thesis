"""Score locked common-land areal rainfall pairs; no forecast tuning or fitting."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import importlib.util
from io import BytesIO
import json
import math
from pathlib import Path
from statistics import fmean, median
from tarfile import open as taropen
from urllib.request import Request, urlopen

from osgeo import gdal, osr
from footprint import crs, need
from inventory import D, derive, dt, LOCK_SHA, ROSTER_SHA

PIN = {
    "inventory_receipt.json":"2b0740fa682d1e066f2eb1588f42e1fa3d71a0445b25c1084988a0d9aa32f3bd",
    "footprints.json":"28b295c8b34be32d25dec4007e49538865f45b7a10067c738f615b8108c5c694",
    "PROTOCOL.md":LOCK_SHA,"roster.csv":ROSTER_SHA,
    "verify.py":"2026f261b9ad8c4c4b9362a51d271480aa7d29152e9ebcf07eed67291b57759c",
}

def digest(b):
    return sha256(b).hexdigest()

def pinned(p):
    b=p.read_bytes()
    need(digest(b)==PIN[p.name], f"Changed preregistered input {p.name}")
    return b

def fetch(endpoint):
    h=endpoint["head"]
    size=h["length"]
    key=endpoint["key"]
    need(endpoint["status"]=="metadata_candidate" and bool(h["etag"]),"Source did not pass preflight")
    headers={"If-Match":h["etag"],"Accept-Encoding":"identity"}
    if key.startswith("f"):
        index=endpoint["index"]
        start,end=index["start"],index["end_inclusive"]
        expected=f"bytes {start}-{end}/{size}"
        headers["Range"]=f"bytes={start}-{end}"
        size=end-start+1
    url=endpoint["url"]
    with urlopen(Request(url,headers=headers),timeout=24) as r:
        need(r.url==url and r.headers.get("ETag")==h["etag"],"Changed archive object/version")
        if key.startswith("f"):
            need(r.status==206 and r.headers.get("Content-Range")==expected,"Bad forecast range")
        else:
            need(r.status==200,"Bad observation archive")
        data=r.read(size+1)
        need(len(data)==size,"Unexpected archive content length")
    return data

def files(case, paths, records):
    parsed={}
    case.mkdir()
    for key in ("f24","f48","stage_end"):
        data=fetch(records[key])
        original=digest(data)
        if key=="stage_end":
            day=dt(paths["end"]).strftime("%Y%m%d")
            name=f"ncep_stage_iv_source_files_{day}/conus_{day}_24h.grb2"
            with taropen(fileobj=BytesIO(data),mode="r:") as tar:
                matches=[m for m in tar.getmembers() if m.name==name]
                need(len(matches)==1 and matches[0].isreg(),"Unique CONUS regular member required")
                stream=tar.extractfile(matches[0])
                data=stream.read(3_000_001)
                need(len(data)==matches[0].size and len(data)<=3_000_000,"Bad observation size")
        target=case/(key+".grb2")
        target.write_bytes(data)
        parsed[key]={"raw_archive_or_range_sha256":original,"grib_sha256":digest(data),"path":target}
    return parsed

def pair(f24,f48,obs,times):
    cycle,start,end=[dt(times[k]) for k in ("cycle","start","end")]
    need([a["kind"] for a in (f24,f48,obs)]==[1,1,0]
         and [a["duration_hours"] for a in (f24,f48,obs)]==[24,48,24],"Forecast/analysis roles or duration mismatch")
    need(f24["generating_process"]==f48["generating_process"] and f24["grid_sha256"]==f48["grid_sha256"]
         and f24["reference"]==f48["reference"]==f24["start"]==f48["start"]==cycle,
         "Cross-run or mismatched grid")
    need(f24["end"]==obs["start"]==start and f48["end"]==obs["end"]==end,"Window mismatch")

class Field:
    def __init__(self,path):
        self.ds=gdal.Open(str(path))
        need(self.ds and self.ds.RasterCount==1,"Expected one raster field")
        self.band=self.ds.GetRasterBand(1)
        need(self.band.GetMetadataItem("GRIB_UNIT")=="[kg/(m^2)]" and self.band.GetMetadataItem("GRIB_SHORT_NAME")=="0-SFC"
             and self.band.GetMetadataItem("GRIB_PDS_PDTN")=="8","Decoder unit/surface mismatch")
        target=self.ds.GetSpatialRef()
        target.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
        self.transform=osr.CoordinateTransformation(crs(5070),target)
        self.inverse=gdal.InvGeoTransform(self.ds.GetGeoTransform())
        self.data=self.band.ReadAsArray()
        self.mask=self.band.GetMaskBand().ReadAsArray()
        self.nodata=self.band.GetNoDataValue()
        need(self.inverse is not None and self.data.shape == self.mask.shape,"Invalid raster or mask")
    def sample(self,x,y):
        lon,lat,_=self.transform.TransformPoint(x,y)
        ix,iy=map(math.floor,gdal.ApplyGeoTransform(self.inverse,lon,lat))
        if not (0<=iy<self.data.shape[0] and 0<=ix<self.data.shape[1]) or not self.mask[iy,ix]:
            return None
        v=float(self.data[iy,ix])
        return v if math.isfinite(v) and v>=0 and v!=self.nodata else None

def value(a,b,o):
    if any(x is None for x in (a,b,o)) or b-a < -0.05:
        return None
    return max(0,b-a),a,o,(b<a)

def summarize(rows):
    if len(rows)<6:
        return None
    deltas=[r["candidate_minus_persistence_absolute_error_mm"] for r in rows]
    return {
        "n":len(rows),"mean_candidate_minus_persistence_absolute_error_mm":fmean(deltas),
        "median_mm":median(deltas),"wins_ties_losses":[sum(x < -0.01 for x in deltas),
          sum(abs(x)<=.01 for x in deltas),sum(x>.01 for x in deltas)],
        "leave_one_storm_out_mean_range_mm":[f(v) for f in (min,max) for v in [[fmean(deltas[:i]+deltas[i+1:]) for i in range(len(deltas))]]],
    }

def main():
    p=ArgumentParser(description=__doc__)
    for name in ("footprints","verify","out"):p.add_argument(name,type=Path)
    a=p.parse_args()
    gdal.UseExceptions()
    version=(gdal.VersionInfo("RELEASE_NAME"),osr.GetPROJVersionMajor(),osr.GetPROJVersionMinor(),osr.GetPROJVersionMicro())
    need(version==("3.10.3",9,6,0),"Match frozen GDAL/PROJ")
    inv=json.loads(pinned(D/"inventory_receipt.json"))
    land=json.loads(pinned(D/"footprints.json"))
    pinned(D/"PROTOCOL.md")
    roster={r["case_id"]:r for r in csv.DictReader(pinned(D/"roster.csv").decode().splitlines())}
    pinned(a.verify)
    loader=importlib.util.spec_from_file_location("discovery_grib",a.verify)
    parser=importlib.util.module_from_spec(loader)
    loader.loader.exec_module(parser)
    need(len(roster)==8 and set(inv["archive_keys"])==set(roster)=={r["case_id"] for r in land["cases"]},"Case roster mismatch")
    a.out.mkdir()
    ledger=[]
    for l in land["cases"]:
        case=l["case_id"]
        expected=derive(roster[case])
        need(expected==inv["archive_keys"][case],"Archive choice departed from roster")
        record={"case_id":case,"land_centers":l["GSHHG_land_centers"],"status":"rejected"}
        ledger.append(record)
        try:
            xy=(a.footprints/(case+".csv")).read_bytes()
            need(digest(xy)==l["csv_sha256"] and l["land_gate"],"Changed footprint or insufficient land support")
            parts={m["key"]:m for m in inv["cases"] if m["case_id"]==case}
            need(all(parts[k]["url"]==expected[k] for k in ("f24","f48","stage_end")),"Changed source URL")
            f=files(a.out/case,expected,parts)
            headers=[parser.parse(v["path"].read_bytes()) for v in f.values()]
            record["sources"]={k:{x:y for x,y in n.items() if x!="path"} for k,n in f.items()}
            pair(*headers,expected)
            fields=[Field(v["path"]) for v in f.values()]
            for field,h in zip(fields,headers):
                need(int(field.band.GetMetadataItem("GRIB_REF_TIME"))==h["reference"].timestamp()
                     and int(field.band.GetMetadataItem("GRIB_VALID_TIME"))==h["end"].timestamp(),"Decoder clock mismatch")
            vals=[]
            for point in csv.DictReader(xy.decode().splitlines()):
                v=value(*(field.sample(int(point["x_5070"]),int(point["y_5070"])) for field in fields))
                if v is not None: vals.append(v)
            n=len(vals)
            ratio=n/l["GSHHG_land_centers"]
            record.update(common_valid_centers=n,common_valid_fraction=ratio,
                          clipped_rounding_centers=sum(v[3] for v in vals))
            need(ratio>=0.95,"Below 95% common valid support")
            candidate,persist,obs=[fmean(x) for x in list(zip(*vals))[:3]]
            d=abs(candidate-obs)-abs(persist-obs)
            record.update(status="complete",forecast_mm=candidate,persistence_mm=persist,
                          stage_iv_mm=obs,forecast_error_mm=candidate-obs,persistence_error_mm=persist-obs,
                          candidate_minus_persistence_absolute_error_mm=d,
                          dry_absolute_error_mm=abs(obs))
        except (OSError, ValueError, RuntimeError, KeyError) as e:
            record["reason"]=f"{type(e).__name__}: {e}"
    complete=[r for r in ledger if r["status"]=="complete"]
    print(json.dumps({"protocol_sha256":LOCK_SHA,"roster_sha256":ROSTER_SHA,"cases":ledger,
           "primary_aggregate":summarize(complete),"scope":"Archived-coherent only; no operational receipt or prospective claims"},
           sort_keys=True,indent=2))

if __name__=="__main__":
    main()
