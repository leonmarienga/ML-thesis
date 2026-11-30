"""Independently verify the paired archive summaries using exact decimal arithmetic."""
from decimal import Decimal as D
from pathlib import Path
import csv, hashlib, io, json
from zipfile import ZipFile

source=Path("pinned-inputs")
raw=Path("usgs")
original=json.loads(Path("receipt.json").read_bytes())
expected=json.loads(Path("score.json").read_bytes())
def read_forecast(rec, label):
    p=source/rec["source_url"].split("/")[-1]
    assert hashlib.sha256(p.read_bytes()).hexdigest()==rec["sha256"]
    with ZipFile(p) as z:
        data=list(csv.reader(io.StringIO(z.read(rec["archive_members"][0]).decode("utf-8-sig"))))
    ix=tuple(i for i,(n,kind) in enumerate(zip(data[0],data[1],strict=True)) if (n,kind)==("SHEC1","QINE"))
    t=label[:10]+" "+label[11:19]
    rows=[row for row in data[2:] if row[0]==t]
    assert len(rows)==1 and len(ix)==rec["station_parameter_counts"]["QINE"]
    return sorted(D(rows[0][i])*1000 for i in ix)

def close(actual,expected):
    assert abs(D(str(actual))-D(str(expected)))<=D("1e-8"),(actual,expected)
def quantile(x,qq):
    at=D(len(x)-1)*qq
    start=int(at)
    return x[start]+(at-start)*(x[min(start+1,len(x)-1)]-x[start])

verified=[]
for cycle, r in expected["episodes"].items():
    assert "matched" in r, "Unexpected exclusion in this frozen result"
    receipts={p["product"]:p for p in original["records"] if p["cycle"]==cycle}
    have=(raw/(cycle+".json")).read_bytes()
    assert hashlib.sha256(have).hexdigest()==r["usgs_sha256"]
    obs=json.loads(have)["features"]
    for row in r["matched"]:
        target=row["valid_time_utc"]
        same=[p["properties"] for p in obs if p["properties"]["time"].replace("Z","+00:00")==target]
        assert len(same)==1 and same[0]["approval_status"]=="Approved"
        y=D(str(same[0]["value"]))
        assert D(str(row["obs_cfs"]))==y
        ens=read_forecast(receipts["ensemble"],target)
        det,=read_forecast(receipts["deterministic"],target)
        median=quantile(ens,D("0.5")); lo=quantile(ens,D("0.1")); hi=quantile(ens,D("0.9"))
        for c,e in [("ens_median_cfs",median),("det_cfs",det),("p10_cfs",lo),("p90_cfs",hi),
                    ("ens_signed_error_cfs",median-y),("det_signed_error_cfs",det-y),
                    ("ens_absolute_error_cfs",abs(median-y)),("det_absolute_error_cfs",abs(det-y))]:
            close(row[c],e)
        assert row["central_80_contains_observed"]==(lo<=y<=hi)
        verified.append(dict(cycle=cycle,valid_time_utc=target,observed_cfs=str(y),ensemble_cfs=list(map(str,ens)),
                             deterministic_cfs=str(det),ensemble_absolute_error_cfs=str(abs(median-y)),
                             deterministic_absolute_error_cfs=str(abs(det-y))))
for key, r in expected["summary"].items():
    subset=[x for x in verified if x["cycle"] in r["episodes"]]
    assert len(subset)==r["matched_rows"]==2*len(r["episodes"])
    for k,name in [("ens","ensemble"),("det","deterministic")]:
        v=sum(D(row[name+"_absolute_error_cfs"]) for row in subset)/D(len(subset))
        close(r["equal_episode_mae_cfs"][k],v)
print(json.dumps({"scope":"independent decimal verification of pinned publishable rows","case_hours":verified},indent=2,sort_keys=True))
