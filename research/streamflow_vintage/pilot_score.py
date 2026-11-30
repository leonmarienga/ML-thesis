"""Locked NOAA NWM v3 retrospective versus lagged gauge observation pilot."""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import fmean

import numpy as np
import zstandard as zstd

PINS = {
 "NWM_PILOT_PROTOCOL.md":"f6a644b4321a6c56983e11a01771ec6a07dc29bc74549a67beafaad4c9a78aa9",
 "crosswalk.json":"68ab3cf1d7430a66e633490e752434c41fd5d7bc4283e47486f51a217c5b5afa",
 "nwm-zmetadata.json":"88d9c32df2d869331011b0bfb89307937ab2380403760a87021409d07bb0ccb6",
 "pilot/time-489.zst":"7aa27b4b3abcf49581d4f6c3564d2c1b0bfcb82cdf3a9f571eabe3e600ade54a",
 "pilot/streamflow-489.65.zst":"9a650113353c1d63d2cfda7601557ba8881ed7bb1ecb349bf4ecfd9f0999dcca",
 "pilot/07378500.json":"4ebbfcfb707ff7ae6f34b2e0044d5b212d69810046190bf68b5866397e26109d",
 "pilot/07377500.json":"38f3dd2a1f2864910b9a7e2ba955566f35d7967ac0fd5c95d39e4ecffe740ffa",
}
ROSTER = {"07378500":18990204,"07377500":18988724}
HOUR=timedelta(hours=1)
DAY=24*HOUR
START=datetime(2016,8,10,tzinfo=timezone.utc)
COUNT=288
END=START+COUNT*HOUR
CFS=0.028316846592

def read(p):
    return json.loads(p.read_bytes())

def need(x,msg):
    if not x: raise ValueError(msg)

def stamp(t):
    return t.isoformat(timespec="seconds").replace("+00:00","Z")

def checkfiles(p):
    for name,hashval in PINS.items():
        need(hashlib.sha256((p/name).read_bytes()).hexdigest()==hashval,"Changed input: "+name)

def decode(path,shape,meta):
    dt=np.dtype(meta["dtype"])
    need(meta["compressor"]["id"]=="zstd" and meta["order"]=="C" and not meta["filters"] and meta["chunks"]==list(shape),"Chunk layout")
    n=dt.itemsize*math.prod(shape)
    raw=zstd.ZstdDecompressor().decompress(path.read_bytes(),max_output_size=n)
    need(len(raw)==n,"Truncated chunk")
    return np.frombuffer(raw, dtype=dt).reshape(shape)

def model(root):
    metadata=read(root/"nwm-zmetadata.json")["metadata"]
    need(metadata[".zattrs"]["model_configuration"]=="retrospective","Not the locked archive")
    time=metadata["time/.zattrs"]
    scale=metadata["streamflow/.zattrs"]
    need(time["calendar"]=="proleptic_gregorian" and time["units"].startswith("hours since ") and
        scale["_ARRAY_DIMENSIONS"]==["time","feature_id"] and scale["units"]=="m3 s-1",
        "Unexpected time or units")
    enc=metadata["streamflow/.zarray"]
    factor=scale["scale_factor"]
    need(enc["fill_value"]==scale["missing_value"]==-999900 and abs(factor-.01)<1e-9 and scale["add_offset"]==0,"Unexpected packing or missing mask")
    origin=datetime.fromisoformat(time["units"].split(" since ")[1]).replace(tzinfo=timezone.utc)
    ts=decode(root/"pilot/time-489.zst",(672,),metadata["time/.zarray"])
    expected=np.arange(489*672,(489+1)*672)
    need(np.array_equal(ts,expected),"Stored time axis differs from coordinate offsets")
    times=[origin+int(t)*HOUR for t in ts]
    need(set(START+i*HOUR for i in range(-24,COUNT)) <= set(times),"Locked interval not present")
    mat=decode(root/"pilot/streamflow-489.65.zst",(672,30000),enc)
    crosswalk=read(root/"crosswalk.json")["gages"]
    out={}
    for site,reach in ROSTER.items():
        c=crosswalk[site]; x=c["raw_archive_matches"][0]
        need(c["count"]==1 and c["verified_current_nwps_agreement"] and x["reach_id"]==reach and x["streamflow_feature_chunk"]==65,"Crosswalk mismatch")
        col=x["index"]-65*30000
        rawv=mat[:,col]
        need(np.all((rawv>=0)|(rawv==enc["fill_value"])),"Unexpected negative simulated discharge")
        out[site]={t:None if v==enc["fill_value"] else float(v)*factor+scale["add_offset"] for t,v in zip(times,rawv)}
    return out

def observed(root,site):
    doc=read(root/"pilot"/(site+".json"))
    f=doc["features"]
    need(doc["type"]=="FeatureCollection" and doc["numberReturned"]==len(f) and not any(x["rel"]=="next" for x in doc["links"]),"USGS page incomplete")
    cand=defaultdict(list); counters=Counter(); series=set()
    for entry in f:
        p=entry["properties"]
        need(p["monitoring_location_id"]=="USGS-"+site and p["parameter_code"]=="00060"
                and p["unit_of_measure"]=="ft^3/s" and p["statistic_id"]=="00011","USGS series or units")
        t=datetime.fromisoformat(p["time"])
        need(t.tzinfo is not None and START-DAY<=t<END,"USGS timestamp outside locked request")
        t=t.astimezone(timezone.utc)
        counters["records_all"]+=1
        counters["approved_all"]+=p["approval_status"]=="Approved"
        series.add(p["time_series_id"])
        if t.minute or t.second or t.microsecond:
            counters["off_hour"]+=1
            continue
        cand[t].append(p)
    need(len(series)<=1,"Multiple returned continuous time-series IDs: no score")
    obs={}
    for t,rows in cand.items():
        if len(rows)!=1:
            counters["ambiguous_exact_hours"]+=1
            continue
        p=rows[0]
        if p["approval_status"]!="Approved":
            counters["not_approved_exact_hours"]+=1
            continue
        v=float(p["value"])
        if not math.isfinite(v) or v<0:
            counters["nonfinite_or_negative_exact_hours"]+=1
            continue
        obs[t]=p
        for q in p["qualifier"] or []:
            counters["approved_hours_with_"+q]+=1
    return obs,dict(counters),doc["timeStamp"]

def series_metrics(rows):
    result={}
    for key in ("nwm_cms","persistence_cms"):
        err=[r[key]-r["observed_cms"] for r in rows]
        result[key]={"mae_cms":fmean(map(abs,err)),"signed_bias_cms":fmean(err)}
    for key in ("observed_cms","nwm_cms","persistence_cms"):
        winner=max(rows,key=lambda r:r[key])
        result[key].update({"sampled_peak_cms":winner[key],"sampled_peak_utc":winner["time_utc"]}) if key in result else result.update({key:{"sampled_peak_cms":winner[key],"sampled_peak_utc":winner["time_utc"]}})
    for key in ("nwm_cms","persistence_cms"):
        result[key]["sampled_peak_timing_error_hours"]=(datetime.fromisoformat(result[key]["sampled_peak_utc"])-datetime.fromisoformat(result["observed_cms"]["sampled_peak_utc"]))/HOUR
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("data",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    checkfiles(a.data)
    sims=model(a.data)
    summary={}
    output=[]
    for site in ROSTER:
        obs,counters,clock=observed(a.data,site)
        rows=[]
        for j in range(COUNT):
            t=START+j*HOUR
            cur=obs.get(t);lag=obs.get(t-DAY)
            r=dict(gage=site,time_utc=stamp(t),nwm_cms=sims[site].get(t),observed_cfs=float(cur["value"]) if cur else None,
                   observed_cms=float(cur["value"])*CFS if cur else None,lag24_cfs=float(lag["value"]) if lag else None,
                   persistence_cms=float(lag["value"])*CFS if lag else None,
                   observed_approval=cur["approval_status"] if cur else None,lag_approval=lag["approval_status"] if lag else None,
                   observed_qualifier=json.dumps(cur["qualifier"]) if cur else None,lag_qualifier=json.dumps(lag["qualifier"]) if lag else None)
            r["common"]=all(r[k] is not None for k in ("nwm_cms","observed_cms","persistence_cms"))
            rows.append(r)
        common=[r for r in rows if r["common"]]
        days=len({r["time_utc"][:10] for r in common})
        current=[r for r in rows if r["nwm_cms"] is not None and r["observed_cms"] is not None]
        report_ok=len(common)*5>=COUNT*4 and days==12
        summary[site]={"expected":COUNT,"common":len(common),"common_days":days,
                        "approved_observation_exact_hour_count":sum(r["observed_cms"] is not None for r in rows),
                        "finite_nwm_exact_hour_count":sum(r["nwm_cms"] is not None for r in rows),
                        "current_pair_rows_descriptive":len(current),"score_status":"scored" if report_ok else "withheld_coverage",
                        "archive_fetch_clock_not_first_release":clock,"query_counts":counters,
                        "metrics":series_metrics(common) if report_ok else None}
        output.extend(rows)
    a.out.mkdir()
    with (a.out/"hydrograph.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(output[0]),lineterminator="\n");w.writeheader();w.writerows(output)
    (a.out/"pilot_results.json").write_text(json.dumps({"sites":summary,"pins":PINS,
         "scope":"One related historical event, archived open-loop simulation versus 24h persistence; not prospective forecasting.",
         "numpy":np.__version__,"zstandard":zstd.__version__},indent=2,sort_keys=True,allow_nan=False)+"\n")

if __name__=="__main__":
    main()
