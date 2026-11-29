"""Read header and index metadata only for the locked candidate archive objects."""
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

D = Path(__file__).resolve().parent
ROSTER_SHA = "aa2bd3ab61e9aba5852e74e6e24c501f41680e411b7f71d65f2e1b5a4e18dc42"
LOCK_SHA = "0b2499bfdf3103af28c2846d2c93838f279ad375075d4e3f3e6019d255702c93"
EARLIEST = datetime(2021, 1, 1, tzinfo=timezone.utc)
LATEST = datetime(2024, 9, 20, tzinfo=timezone.utc)
FORECAST = "https://noaa-hrrr-bdp-pds.s3.amazonaws.com/"
STAGE = "https://water.noaa.gov/resources/downloads/precip/stageIV/"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def z(x):
    return x.isoformat().replace("+00:00","Z")

def derive(row):
    when = dt(row["anchor_utc"])
    require(when.tzinfo == timezone.utc and EARLIEST <= when < LATEST, "Outside historical physical cohort")
    require(row["case_id"].endswith(str(when.year)), "Storm year mismatch")
    start = when.replace(hour=12,minute=0,second=0,microsecond=0)
    if when < start:
        start -= timedelta(days=1)
    end = start + timedelta(days=1)
    cycle = start - timedelta(days=1)
    h0 = f"{FORECAST}hrrr.{cycle:%Y%m%d}/conus/hrrr.t12z.wrfsfcf"
    s0 = f"{STAGE}{end:%Y/%m/%d}/ncep_stage_iv_source_files_{end:%Y%m%d}.tar"
    return {"cycle":z(cycle),"start":z(start),"end":z(end),
            "f24":h0+"24.grib2","f48":h0+"48.grib2","stage_end":s0}

def head(url):
    require(url.startswith((FORECAST,STAGE)), "Undeclared archive")
    with urlopen(Request(url,method="HEAD",headers={"User-Agent":"thesis-rainfall-inventory/1"}),timeout=12) as r:
        require(r.status == 200 and r.url==url, "Unexpected archive response or redirect")
        return {"status":r.status, "length":int(r.headers["Content-Length"]),
                "last_modified":z(parsedate_to_datetime(r.headers["Last-Modified"])),
                "etag":r.headers.get("ETag"),"accept_ranges":r.headers.get("Accept-Ranges")}

def index(url):
    require(url.startswith(FORECAST) and url.endswith(".grib2.idx"), "Only text forecast inventories may be requested with GET")
    with urlopen(Request(url,headers={"User-Agent":"thesis-rainfall-inventory/1"}),timeout=12) as r:
        require(r.status == 200 and r.url==url, "Unexpected index response or redirect")
        raw = r.read(100001)
        require(len(raw) <= 100000, "Index too large")
        return raw

def extract(raw, cyc, hour, length):
    rows = [line.split(":") for line in raw.decode("ascii").splitlines()]
    labels = {f"0-{hour} hour acc fcst",f"0-{hour//24} day acc fcst"}
    target = ["d="+dt(cyc).strftime("%Y%m%d%H"),"APCP","surface"]
    matches = [i for i,row in enumerate(rows) if row[2:5]==target and len(row)>=6 and row[5] in labels]
    require(len(matches)==1, "Cumulative surface APCP not uniquely indexed")
    i=matches[0]
    require(i+1<len(rows), "Unbounded next message")
    at, stop = int(rows[i][1]),int(rows[i+1][1])
    require(0 <= at < stop <= length and stop-at <= 5_000_000, "Invalid or oversized byte range")
    return {"message_index":rows[i][0],"index_label":rows[i][5],"start":at,"end_inclusive":stop-1,"sha256":digest(raw)}

def record(job):
    case,key,values = job
    url=values[key]
    result={"case_id":case,"key":key,"url":url,"status":"metadata_gate_failed"}
    try:
        headers=head(url)
        result["head"]=headers
        if key!="stage_end":
            require(headers["accept_ranges"]=="bytes" and bool(headers["etag"]), "Unpinned range object")
            result["index"] = extract(index(url+".idx"),values["cycle"],int(key[1:]),headers["length"])
            cycle=dt(values["cycle"])
            require(cycle <= dt(headers["last_modified"]) <= cycle+timedelta(hours=6), "Archive timestamp not cycle-coherent through 18 UTC")
        else:
            require(2_048 <= headers["length"] <= 3_000_000, "Stage IV archive outside bounded content length")
        result["status"]="metadata_candidate"
    except (OSError, ValueError, KeyError) as error:
        result["reason"]=f"{type(error).__name__}: {error}"
    return result

def main():
    raw = (D/"roster.csv").read_bytes()
    require(digest(raw)==ROSTER_SHA and digest((D/"PROTOCOL.md").read_bytes())==LOCK_SHA, "Changed roster or protocol")
    rows = list(csv.DictReader(raw.decode().splitlines()))
    require(len(rows)==8 and len({r["case_id"] for r in rows})==8, "Invalid cohort")
    derived = {r["case_id"]:derive(r) for r in rows}
    jobs = [(i,k,v) for i,v in derived.items() for k in ("f24","f48","stage_end")]
    with ThreadPoolExecutor(max_workers=6) as ex:
        results=list(ex.map(record,jobs))
    full=sum(all(x["status"]=="metadata_candidate" for x in results if x["case_id"]==i) for i in derived)
    print(json.dumps({
        "scope":"HEAD and forecast index only; no GRIB bytes, outcome scores or receipt verification",
        "protocol_sha256":LOCK_SHA,"roster_sha256":ROSTER_SHA,
        "roster_count":len(rows),"metadata_candidate_families":full,
        "archive_keys":derived,"cases":results
    },sort_keys=True,indent=2))

if __name__=="__main__":
    main()
