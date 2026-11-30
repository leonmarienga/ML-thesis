"""Paired archive-only discharge diagnostic; refuses unpinned forecast bytes."""
import argparse
from collections import defaultdict
import csv, hashlib, json, math
from datetime import datetime, timedelta, timezone
import io
from pathlib import Path
import statistics as st
import subprocess
from urllib.parse import urlencode
from zipfile import ZipFile

API="https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items"
SITE="USGS-11456000"
PARAM="00060"
DAYS={"2019022612","2023010912","2024020412"}

def timestamp(s):
    t=datetime.fromisoformat(s)
    return t.replace(tzinfo=timezone.utc) if t.tzinfo is None else t.astimezone(timezone.utc)

def finite(x):
    v=float(x)
    if not math.isfinite(v) or v<0:
        raise ValueError("nonfinite or negative discharge")
    return v

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def acquire(raw, cycles):
    raw.mkdir(parents=True,exist_ok=False)
    for cycle,pair in sorted(cycles.items()):
        key=pair[0]["requested_valid_utc"]
        a=timestamp(key[0])-timedelta(minutes=15)
        b=timestamp(key[1])+timedelta(minutes=15)
        uri=API+"?"+urlencode({"monitoring_location_id":SITE,"parameter_code":PARAM,
                "datetime":a.isoformat()+"/"+b.isoformat(),"limit":1000,"f":"json"})
        dest=raw/(cycle+".json")
        r=subprocess.run(["curl","-fsS","--max-time","25","--max-filesize","4500000",
               "-D",str(raw/(cycle+".headers")),uri,"-o",str(dest)],capture_output=True)
        if r.returncode:
            dest.unlink(missing_ok=True)
        (raw/(cycle+".request")).write_text(json.dumps({"source_url":uri,"exit_code":r.returncode},sort_keys=True)+"\n")

def point_records(path, times):
    if not path.exists():
        raise ValueError("USGS response missing")
    data=json.loads(path.read_bytes())
    if any(x.get("rel")=="next" for x in data.get("links",[])):
        raise ValueError("USGS response unexpectedly paginated")
    groups=defaultdict(list)
    for feature in data["features"]:
        p=feature["properties"]
        if p["monitoring_location_id"]!=SITE or p["parameter_code"]!=PARAM:
            raise ValueError("USGS station or parameter mismatch")
        t=timestamp(p["time"]).isoformat()
        if t in times:
            groups[t].append(p)
    for t in times:
        if len(groups[t])!=1 or groups[t][0]["approval_status"]!="Approved" or groups[t][0]["unit_of_measure"]!="ft^3/s":
            raise ValueError("USGS exact time missing, duplicate, unapproved or wrong unit: "+t)
        finite(groups[t][0]["value"])
    return {t:groups[t][0] for t in times}

def points(f, rec, times):
    if digest(f)!=rec["sha256"]:
        raise ValueError("forecast digest drift")
    got={}
    with ZipFile(f) as z:
        with z.open(z.namelist()[0]) as fp:
            rows=csv.reader(io.TextIOWrapper(fp,encoding="utf-8-sig",newline=""))
            header,params=next(rows),next(rows)
            pick=[i for i,n in enumerate(header) if n=="SHEC1"]
            if set(params[i] for i in pick)!={"QINE"} or len(pick)!=rec["station_parameter_counts"]["QINE"]:
                raise ValueError("forecast code drift")
            for row in rows:
                t=timestamp(row[0]).isoformat()
                if t in times:
                    if t in got:
                        raise ValueError("duplicate forecast time")
                    got[t]=sorted(finite(row[i])*1000 for i in pick)
    if set(got)!=set(times):
        raise ValueError("missing forecast target time")
    return got

def pct(a,p):
    q=(len(a)-1)*p
    lo,hi=math.floor(q),math.ceil(q)
    return a[lo]+(a[hi]-a[lo])*(q-lo)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir",type=Path)
    parser.add_argument("receipt",type=Path)
    parser.add_argument("obs_dir",type=Path)
    parser.add_argument("--acquire",action="store_true")
    a=parser.parse_args()
    cycles=defaultdict(list)
    for row in json.loads(a.receipt.read_bytes())["records"]:
        assert row["valid_hours_found"]==[24,48] and row["decision"].startswith("passes archive/schema")
        cycles[row["cycle"]].append(row)
    assert set(cycles)==DAYS and all({r["product"] for r in pair}=={"ensemble","deterministic"} and len(pair)==2
                                    for pair in cycles.values())
    if a.acquire:
        acquire(a.obs_dir,cycles)
    results={}
    summary={}
    for cycle,pair in sorted(cycles.items()):
        obs=a.obs_dir/(cycle+".json")
        times=pair[0]["requested_valid_utc"]
        assert pair[1]["requested_valid_utc"]==times
        source=json.loads((a.obs_dir/(cycle+".request")).read_bytes())
        results[cycle]={"usgs_source":source,"archive_late":any(p["modified_minus_nominal_seconds"]>24*3600 for p in pair)}
        if obs.exists():
            results[cycle]["usgs_sha256"]=digest(obs)
        try:
            truth=point_records(obs,times)
            model={p["product"]:points(a.archive_dir/p["source_url"].split("/")[-1],p,times) for p in pair}
        except (ValueError, KeyError, OSError) as err:
            results[cycle]["exclusion_reason"]=str(err)
            continue
        matched=[]
        for time in times:
            obsrow=truth[time]
            observed=finite(obsrow["value"])
            en=model["ensemble"][time]
            de=model["deterministic"][time]
            assert len(de)==1
            m=st.median(en)
            lo,hi=pct(en,.1),pct(en,.9)
            matched.append(dict(valid_time_utc=time,obs_cfs=observed,obs_qualifier=obsrow["qualifier"],
                              obs_last_modified=obsrow["last_modified"],obs_approval=obsrow["approval_status"],
                              obs_time_series_id=obsrow["time_series_id"],ens_median_cfs=m,det_cfs=de[0],
                              ens_signed_error_cfs=m-observed,det_signed_error_cfs=de[0]-observed,
                              ens_absolute_error_cfs=abs(m-observed),det_absolute_error_cfs=abs(de[0]-observed),
                              members=len(en),p10_cfs=lo,p90_cfs=hi,min_cfs=en[0],max_cfs=en[-1],
                              central_80_contains_observed=lo<=observed<=hi))
        results[cycle]["matched"]=matched
        results[cycle]["episode_mae_cfs"]={arm:st.mean(x[f"{arm}_absolute_error_cfs"] for x in matched) for arm in ("ens","det")}
    for label,subset in (("all",sorted(DAYS)),("2023_2024",sorted(DAYS-{"2019022612"}))):
        accepted=[x for x in subset if "episode_mae_cfs" in results[x]]
        summary[label]={"episodes":accepted,"matched_rows":2*len(accepted),
          "equal_episode_mae_cfs":{arm:st.mean(results[x]["episode_mae_cfs"][arm] for x in accepted)
                                   for arm in ("ens","det")} if accepted else {},
          "central_80_count":sum(x["central_80_contains_observed"] for e in accepted for x in results[e]["matched"])}
    print(json.dumps({"scope":"known episodes, retrospective archives; no operational or calibrated-performance claim",
                      "episodes":results,"summary":summary},indent=2,sort_keys=True))
if __name__=="__main__":
    main()
