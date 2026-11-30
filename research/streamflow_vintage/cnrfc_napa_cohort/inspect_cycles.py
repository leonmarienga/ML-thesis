"""Run the predeclared three-cycle Napa metadata audit without inspecting forecast values."""
from collections import Counter
import csv
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import BadZipFile, ZipFile

CYCLES = ("2019022612","2023010912","2024020412")
PRODUCTS = {"ensemble":"hefs_csv_hourly","deterministic":"csv_export"}
ORIGIN = "https://www.cnrfc.noaa.gov/csv/"
UTC=timezone.utc

def timestamp(s):
    t = datetime.fromisoformat(s)
    if t.tzinfo is None:
        t=t.replace(tzinfo=UTC)
    return t.astimezone(UTC)

def inspect(folder, cycle, product, suffix):
    name = f"{cycle}_RussianNapa_{suffix}"
    zpath=folder/(name+".zip")
    hdr=folder/(name+".headers")
    transfer=json.loads((folder/(name+".request.json")).read_bytes())
    result={"cycle":cycle,"product":product,"source_url":ORIGIN+name+".zip","request":transfer}
    if not zpath.exists():
        result["decision"]="unavailable to this retrieval; do not infer absence"
        return result
    content=zpath.read_bytes()
    result.update(bytes=len(content),sha256=hashlib.sha256(content).hexdigest())
    try:
        with ZipFile(io.BytesIO(content)) as z:
            members=z.namelist()
            result["archive_members"]=members
            if members!=[name+".csv"]:
                result["decision"]="reject: wrong dated member inventory"
                return result
            with z.open(members[0]) as f:
                rows=csv.reader(io.TextIOWrapper(f,encoding="utf-8-sig",newline=""))
                header=next(rows)
                labels=next(rows)
                if header[0]!="GMT" or labels[0]!="" or len(labels)!=len(header):
                    raise ValueError("unrecognized timestamp/parameter header")
                result["station_parameter_counts"] = dict(sorted(Counter(labels[i] for i,x in enumerate(header) if x=="SHEC1").items()))
                valid=[]
                for row in rows:
                    if len(row)!=len(header):
                        raise ValueError("row width mismatch")
                    # Only the first cell is decoded as a timestamp; discharge cells stay opaque.
                    valid.append(timestamp(row[0]))
                if len(set(valid))!=len(valid) or valid!=sorted(valid):
                    raise ValueError("time keys not unique and chronological")
    except (BadZipFile, StopIteration, ValueError, IndexError, UnicodeError) as e:
        result["decision"]="reject: "+str(e)
        return result
    nominal=datetime.strptime(cycle,"%Y%m%d%H").replace(tzinfo=UTC)
    matched=[nominal+timedelta(hours=i) for i in (24,48)]
    result.update(timestamp_count=len(valid),first_valid_utc=valid[0].isoformat() if valid else None,
                  last_valid_utc=valid[-1].isoformat() if valid else None,
                  requested_valid_utc=[t.isoformat() for t in matched],
                  valid_hours_found=[i for t,i in zip(matched,(24,48),strict=True) if t in valid])
    h=hdr.read_text()
    dates=re.findall(r"^last-modified: (.*)$",h,re.I|re.M)
    if dates:
        modified=parsedate_to_datetime(dates[-1]).astimezone(UTC)
        result.update(last_modified_utc=modified.isoformat(),modified_minus_nominal_seconds=int((modified-nominal).total_seconds()))
    pars=result["station_parameter_counts"]
    if set(pars)!={"QINE"} or (product=="deterministic" and pars["QINE"]!=1) or (product=="ensemble" and pars["QINE"]<=1):
        result["decision"]="reject: missing or mixed site discharge columns"
    elif result["valid_hours_found"]!=[24,48]:
        result["decision"]="reject: missing requested valid time"
    else:
        result["decision"]="passes archive/schema only; no numeric or issue-time claim"
    return result

def acquire(folder, cycle, suffix):
    name=f"{cycle}_RussianNapa_{suffix}"
    zip_file=folder/(name+".zip")
    header_file=folder/(name+".headers")
    if zip_file.exists() or header_file.exists():
        raise ValueError("Use a new directory for acquisition.")
    cmd=["curl","-sS","--proto","=https","--max-time","22","--max-filesize","8000000","-D",str(header_file),
         "-o",str(zip_file),"-w","%{http_code}",ORIGIN+name+".zip"]
    r=subprocess.run(cmd,capture_output=True,text=True)
    transfer={"curl_returncode":r.returncode,"http_code":r.stdout.strip()}
    if r.returncode or transfer["http_code"]!="200":
        zip_file.unlink(missing_ok=True)
    (folder/(name+".request.json")).write_text(json.dumps(transfer,sort_keys=True)+"\n")

if __name__=="__main__":
    path=Path(sys.argv[1])
    if "--acquire" in sys.argv:
        path.mkdir(parents=True,exist_ok=False)
        for cycle in CYCLES:
            for suffix in PRODUCTS.values():
                acquire(path,cycle,suffix)
    observations=[inspect(path,c,p,s) for c in CYCLES for p,s in PRODUCTS.items()]
    print(json.dumps({"scope":"archive metadata only; research outcomes and forecast values not accessed for scoring",
                      "records":observations},indent=2,sort_keys=True))
