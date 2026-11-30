"""Inventory a documented CNRFC HEFS archive without processing flow values."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
import hashlib
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile
NAME="2024100112_FeatherYuba_hefs_csv_hourly.csv"
DIGEST="faa156293221ddfcd926b9360a7445ace3b580f9bf37fd93192171bc71a517e1"
TZ=timezone.utc

def inspect(path, headers):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==DIGEST and len(raw)==1663843
    h=headers.read_text()
    lm=parsedate_to_datetime(re.findall(r"^last-modified: (.*)$",h,re.I|re.M)[0]).astimezone(TZ)
    with ZipFile(path) as archive:
        assert archive.namelist()==[NAME]
        member=archive.getinfo(NAME)
        with archive.open(member) as file:
            lines=csv.reader(io.TextIOWrapper(file,encoding="ascii",newline=""))
            header=next(lines)
            labels=next(lines)
            assert header[0]=="GMT" and labels[0]=="" and len(labels)==len(header)
            counters=Counter(header[1:])
            assert len(counters)==51 and set(counters.values())=={43}
            by_point={}
            for point, parameter in zip(header[1:],labels[1:],strict=True):
                by_point.setdefault(point,set()).add(parameter)
            assert all(len(kind)==1 for kind in by_point.values())
            variables={kind:sorted(point for point,codes in by_point.items() if kind in codes)
                       for kind in ("QINE","SQIN","SSTG")}
            assert {k:len(v) for k,v in variables.items()}=={"QINE":39,"SQIN":11,"SSTG":1}
            assert set().union(*(set(points) for points in variables.values()))==set(counters)
            timestamps=[]
            for record in lines:
                assert len(record)==len(header)
                # No forecast amount is converted, extracted or scored.
                timestamps.append(datetime.fromisoformat(record[0]).replace(tzinfo=TZ))
    nominal=datetime.strptime(NAME[:10],"%Y%m%d%H").replace(tzinfo=TZ)
    assert nominal==timestamps[0] and all(b-a==timedelta(hours=1) for a,b in zip_list(timestamps))
    assert timestamps[-1] > lm > nominal
    return {"scope":"schema and archive timestamp only; no observation, forecast or performance score",
            "example_archive_sha256":DIGEST,"archive_size_bytes":len(raw),"member":NAME,
            "uncompressed_bytes":member.file_size,"nominal_cycle_utc":nominal.isoformat(),
            "archive_last_modified_utc":lm.isoformat(),"archive_minus_nominal_seconds":int((lm-nominal).total_seconds()),
            "forecast_point_codes":sorted(counters),"ensemble_columns_per_point":43,
            "parameter_codes_to_points":variables,"member_year_labels_in_headers":False,"valid_time_rows":len(timestamps),
            "first_valid_time_utc":timestamps[0].isoformat(),"last_valid_time_utc":timestamps[-1].isoformat(),
            "values_scored":0}

def zip_list(seq):
    return zip(seq,seq[1:])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("zip",type=Path)
    p.add_argument("headers",type=Path)
    a=p.parse_args()
    print(json.dumps(inspect(a.zip,a.headers),indent=2,sort_keys=True))
