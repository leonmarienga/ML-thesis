"""Compile only exact source-pinned comparison records into an offline page."""
import csv,hashlib,json,sys,re
from datetime import datetime,timezone
from pathlib import Path
here=Path(__file__).resolve().parent
paths_and_hashes={
 "guidance":"b84941765d172ea1576847b5413f937d00ee0a7050212896ce15cadab8c32311",
 "stage":"4f5c56c68e4992bc87d9d484c48ff61d49bfcc159d97381287c769c291c2681a",
 "fema":"6d384ea4a351ae51b76fa7ec0ab15ddcb9d7e4b43a6f314b7177d124273828af",
 "aar":"e3fa6e30cf80aac3e2147cf60ea834bd47fc0e63ba91852970b473d9e225b111"}
arguments=sys.argv[1:]
assert len(arguments)==5
sources={}
for (key,want),name in zip(paths_and_hashes.items(),arguments[:4],strict=True):
    raw=Path(name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==want,f"Refuse altered {key} source"
    sources[key]=raw.decode()
g,s=(json.loads(sources[f]) for f in ("guidance","stage"))
read=lambda field,k: {r[k]:r["utc"] for r in csv.DictReader(sources[field].splitlines(),delimiter="\t")}
f, a = read("fema","kind"), read("aar","key")
datetime_key=lambda d: datetime.strptime(d,"%Y%m%d%H%M").replace(tzinfo=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
e1,e2=[next(x for x in g["forecast"] if x["issue"]==key) for key in ("202307101508","202307110755")]
assert (datetime_key(e1["issue"]),datetime_key(e2["issue"]))==(a["issue"],f["nws_issue"])
metadata=g["federal_chart_comparison"]
assert datetime_key(metadata["federal_chart_obs_utc"])==f["obs_label"]
assert datetime_key(metadata["bulletin_obs_utc"])<f["nws_issue"]<f["obs_label"]
profiles=[
 ("ju10",a["issue"],"10 July guidance issue", "source-jul10"),
 ("ju11",f["nws_issue"],"11 July guidance issue", "source-jul11"),
 ("graph",f["graph_created"],"11 July graph created", "source-jul11")]
mapping=[
 ("source-jul10","KTAR source / NOAA graphic","source_observation","jul10"),
 ("notice-jul10","KBTV first local warning","local_report","local-jul10"),
 ("source-jul11","KTAR source guidance","source_observation","jul11"),
 ("overlay-jul11","FEMA redisplay overlay","overlay_observation","fema-jul11"),
 ("notice-jul11","KBTV later local statement","local_report","local-jul11")]
assert len(s["rows"])==len(mapping)==5 and g["receipt_admitted"]==0
records=[]; archive={}
for (version,label,role,edition),row in zip(mapping,s["rows"],strict=True):
    t=row["time"].replace("+00:00","Z")
    records.append(dict(context="montpelier",world="historical",station="MONV1",edition=edition,
                        receipt=None,parameter="00065",unit="ft",sample=t,version=version,label=label,role=role,value=row["printed"]))
    key="approved-"+t
    v=dict(context="montpelier",world="historical",station="MONV1",edition="approved-snapshot",receipt=None,
           sample=t,parameter="00065",unit="ft",version=key,label="Approved USGS snapshot",role="archive_observation",value=row["archived"])
    assert key not in archive or archive[key]==v
    archive[key]=v
    records[-1].update(match=row["matched"],approved=row["archived"],approvedAtPrintedPrecision=row["rounded"])
assert {r["version"]:r["sample"] for r in records}=={
    "source-jul10":a["obs"],"notice-jul10":a["obs"],
    "source-jul11":datetime_key(metadata["bulletin_obs_utc"]),
    "overlay-jul11":f["obs_label"],"notice-jul11":"2023-07-11T13:45:00Z"}
assert records[3]["value"]==metadata["federal_chart_obs_ft"] and records[2]["value"]==metadata["bulletin_obs_ft"]
payload=dict(profiles=[dict(key=k,label=label,context="montpelier",station="MONV1",world="historical",
    recipient="reviewer-not-authenticated",edition="jul10" if k=="ju10" else "jul11",cutoff=t,allow=[v])
    for k,t,label,v in profiles],records=records+list(archive.values()),guidanceWMO=[datetime_key(e1["wmo"]),datetime_key(e2["wmo"])])
out=here.joinpath("viewer.in.html").read_text()
for token,replacement in [("@@DATA@@",json.dumps(payload,sort_keys=True,separators=(",",":")).replace("<","\\u003c")),
                          ("@@GATE@@",here.joinpath("gate.js").read_text())]:
    assert out.count(token)==1
    out=out.replace(token,replacement)
assert not re.search(r"@@\w+@@",out)
with Path(arguments[4]).open("x",encoding="utf-8") as f: f.write(out)
print(hashlib.sha256(out.encode()).hexdigest())
