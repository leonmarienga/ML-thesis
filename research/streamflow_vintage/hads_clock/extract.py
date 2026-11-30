"""Bounded parser for four pinned NCEI objects; not a general SHEF decoder."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from hashlib import sha256
import gzip
import json
import re
import sys

root=Path(sys.argv[1])
manifest=Path(__file__).with_name("upstream-SHA256SUMS")
pins={p:h for h,p in (x.split() for x in manifest.read_text().splitlines())}
names={f"HADS-{k}-6328_2024-{d}.dat.gz" for k in ("Data","Metadata") for d in ("035","036")}
if set(pins)!=names:
    raise ValueError("Object list drift")
rows=[]
objects={}
for name,want in sorted(pins.items()):
    p=root/name
    with p.open("rb") as src:
        if sha256(src.read()).hexdigest()!=want:
            raise ValueError("Object bytes changed: "+name)
    objects[name]={"sha256":want,"size_bytes":p.stat().st_size}
    with gzip.open(p,"rt",encoding="latin1") as f:
        if "Metadata" in name:
            picked=[line.rstrip("\r\n") for line in f if line.split("|",2)[1:2]==["SHEC1"]]
            assert len(picked)==1
            fields=picked[0].split("|")
            assert fields[:5]==["DDEC363C","SHEC1","USGS01"," CA","MTR"]
            objects[name]["site_metadata_line"]=picked[0].rstrip()
            continue
        marker=None
        heading=None
        for index,line in enumerate(f,1):
            # Universal newlines may split CRCRLF; row index is for this parser only.
            line=line.strip()
            if re.fullmatch(r"####\d+####",line):
                marker=line; heading=None
            if line.startswith("SRUS90 KWOH"):
                heading=line
            if "SHEC1" not in line or not re.match(r"^\.[AEB][A-Z0-9]?\s+SHEC1\b",line):
                continue
            m=re.fullmatch(r"\.A SHEC1 (2024020[34]) DH(\d{4})/(HGIRG|VBIRG) (-?\d+[.]\d+)",line)
            w=re.fullmatch(r"SRUS90 KWOH (\d{6})",heading or "")
            assert marker is not None and m and w,(name,index,line,heading)
            expected_day="03" if "035" in name else "04"
            assert m[1][-2:]==expected_day and w[1][:2]==expected_day
            observed=datetime.strptime(m[1]+m[2],"%Y%m%d%H%M").replace(tzinfo=timezone.utc)
            header=datetime.strptime("202402"+w[1],"%Y%m%d%H%M").replace(tzinfo=timezone.utc)
            lag=(header-observed).total_seconds()/60
            assert 0<=lag<60 and lag.is_integer()
            rows.append({"file":name,"line":line,"marker_semantics_unverified":marker,
                         "wmo":heading,"observation_utc":observed.isoformat(),"heading_utc":header.isoformat(),
                         "heading_minus_observation_minutes":int(lag),"code":m[3]})
counts=Counter((r["file"],r["code"]) for r in rows)
assert len(counts)==4 and set(counts.values())=={96}
expected=set(range(0,24*60,15))
summary={}
for name in sorted(n for n in names if "Data" in n):
    items=[r for r in rows if r["file"]==name and r["code"]=="HGIRG"]
    assert len({r["observation_utc"] for r in items})==96
    obs=[datetime.fromisoformat(r["observation_utc"]) for r in items]
    assert {x.hour*60+x.minute for x in obs}==expected
    head=[r["heading_minus_observation_minutes"] for r in items]
    summary[name]={"unique_stage_rows":len(items),"heading_lag_min_minutes":min(head),
                   "heading_lag_max_minutes":max(head),"observed_day":obs[0].date().isoformat()}
cutoff=datetime(2024,2,4,12,tzinfo=timezone.utc)
items=[r for r in rows if r["code"]=="HGIRG" and datetime.fromisoformat(r["heading_utc"])<=cutoff]
last=max(items,key=lambda r:r["observation_utc"])
print(json.dumps({"objects":objects,"summary":summary,"all_station_rows":len(rows),"station_rows":rows,
    "nominal_cutoff_utc":cutoff.isoformat(),"latest_stage_by_heading_only":last,"receipt_clock_proved":False,
    "station_discharge_records_in_sample":0},indent=2,sort_keys=True))
