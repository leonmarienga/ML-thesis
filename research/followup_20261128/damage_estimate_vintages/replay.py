"""Report all admissible vintages, never replace an earlier source with later estimates."""
import csv
from datetime import date, datetime, time, timedelta, timezone
import sys
from zoneinfo import ZoneInfo

def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter="\t"))

def utc(s):
    return datetime.fromisoformat(s).astimezone(timezone.utc)

def available(r):
    if r["mode"]=="corroborated_metadata":
        assert r["clock"].endswith("Z")
        return utc(r["clock"])
    assert r["mode"]=="date_only" and not r["clock"]
    day=date.fromisoformat(r["native_date"])+timedelta(days=1)
    return datetime.combine(day,time(),ZoneInfo(r["tz"])).astimezone(timezone.utc)

v=read("VINTAGES.tsv")
w=csv.writer(sys.stdout,delimiter="\t",lineterminator="\n")
w.writerow(("test","cutoff_utc","eligible_publications","eligible_vintages"))
for c in read("CUTOFFS.tsv"):
    admitted=[r for r in v if r["episode"]==c["episode"] and available(r)<=utc(c["utc"])]
    amount={r["vintage"]:r["relation"]+r["usd"] for r in admitted}
    w.writerow((c["test"],c["utc"],";".join(r["id"] for r in admitted),
                ";".join(k+":"+s for k,s in amount.items())))
