import json,csv
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
from hashlib import sha256
from urllib.parse import parse_qs,urlparse

def read(f): return json.loads(Path(f).read_text())
def exact(x): return Decimal(x)
rows=[]
for r in csv.DictReader(Path("KEYS.tsv").read_text().splitlines(),delimiter="\t"):
 f=r["file"]
 d=read(f)
 assert d["type"]=="FeatureCollection" and d["numberReturned"]==len(d["features"])==1
 assert not any(k.get("rel")=="next" for k in d.get("links",[]))
 jf=d["features"][0]; p=jf["properties"]
 t=r["time_utc"]
 q=[j["href"] for j in d["links"] if j["rel"]=="self"]
 assert len(q)==1
 u=urlparse(q[0]); assert (u.scheme,u.netloc,u.path)==("https","api.waterdata.usgs.gov","/ogcapi/v1/collections/continuous/items")
 start=t.replace("+00:00","Z"); end=start[:-3]+"59Z"
 assert parse_qs(u.query)==dict(monitoring_location_id=["USGS-04286000"],parameter_code=["00065"],datetime=[start+"/"+end],limit=["10"],f=["json"])
 assert p["time"]==t
 assert (p["monitoring_location_id"],p["parameter_code"],p["statistic_id"])==("USGS-04286000","00065","00011")
 assert p["unit_of_measure"]=="ft" and p["approval_status"]=="Approved" and p["qualifier"] is None
 target=exact(r["printed_ft"]); actual=exact(p["value"])
 rounded=actual.quantize(target,rounding=ROUND_HALF_UP)
 rows.append(dict(time=t,artifact=r["artifact"],printed=str(target),archived=str(actual),
    rounded=str(rounded),matched=rounded==target,raw_difference_ft=str(actual-target),
    feature=jf["id"],timeseries=p["time_series_id"],snapshot_last_modified=p["last_modified"]))
assert len({x["time"] for x in rows})==len({x["feature"] for x in rows})==4
assert len({x["timeseries"] for x in rows})==len({x["snapshot_last_modified"] for x in rows})==1
print(json.dumps(dict(rows=rows,source_keys=4,label_comparisons=len(rows),
      compatible_labels=sum(x["matched"] for x in rows)),indent=2,sort_keys=True))
