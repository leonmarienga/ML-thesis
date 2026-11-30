"""Independent time/coordinate/measurement join and score verification."""
import argparse
import csv
import json
import math
import struct
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean
import zstandard

p=argparse.ArgumentParser()
for k in ("raw","result"):
    p.add_argument(k,type=Path)
a=p.parse_args()
raw=a.raw
output=a.result
hour=timedelta(hours=1)
epoch=datetime(1979,2,1,1,tzinfo=timezone.utc)
flow=zstandard.ZstdDecompressor().decompress((raw/"pilot/streamflow-489.65.zst").read_bytes(),max_output_size=672*30000*4)
time=zstandard.ZstdDecompressor().decompress((raw/"pilot/time-489.zst").read_bytes(),max_output_size=672*8)
crosswalk={"07378500":11598,"07377500":11255}
o=json.loads((output/"pilot_results.json").read_text())
with (output/"hydrograph.csv").open(newline="") as f:
    rows=list(csv.DictReader(f))
assert len(rows)==len({(r["gage"],r["time_utc"]) for r in rows})==576
def asnum(t):
    return float(t) if t else None
for site,col in crosswalk.items():
    v=json.loads((raw/"pilot"/f"{site}.json").read_bytes())
    obs={}
    for x in v["features"]:
        p=x["properties"]; d=datetime.fromisoformat(p["time"]).astimezone(timezone.utc)
        if d.minute==d.second==d.microsecond==0:
            obs.setdefault(d,[]).append(p)
    get=lambda t: obs[t][0] if t in obs and len(obs[t])==1 and obs[t][0]["approval_status"]=="Approved" else None
    g=sorted((i for i in rows if i["gage"]==site),key=lambda x:x["time_utc"])
    assert len(g)==288
    common=[]
    for i,r in enumerate(g):
        t=datetime.fromisoformat(r["time_utc"])
        assert t==datetime(2016,8,10,tzinfo=timezone.utc)+i*hour
        ix=311+i
        k=struct.unpack_from("<q",time,ix*8)[0]
        assert epoch+k*hour==t
        nwm=struct.unpack_from("<i",flow,(ix*30000+col)*4)[0]*0.009999999776482582
        assert abs(asnum(r["nwm_cms"])-nwm)<1e-10
        x=get(t); z=get(t-24*hour)
        for answer,v,cfs,qualifier in [(x,"observed_cms","observed_cfs","observed_qualifier"),(z,"persistence_cms","lag24_cfs","lag_qualifier")]:
            if answer:
                assert abs(asnum(r[v])-float(answer["value"])*.028316846592)<1e-10
                assert asnum(r[cfs])==float(answer["value"]) and json.loads(r[qualifier])==answer["qualifier"]
            else:
                assert r[v]==r[cfs]==""
        assert (r["common"]=="True")==bool(x and z)
        if x and z:
            common.append((t,asnum(r["observed_cms"]),nwm,asnum(r["persistence_cms"])))
    status=o["sites"][site]
    assert len(common)==status["common"] and len({t.date() for t,*_ in common})==status["common_days"]==12
    for i,n in ((1,"observed_cms"),(2,"nwm_cms"),(3,"persistence_cms")):
        stat=status["metrics"][n]
        peak=max(common,key=lambda r:r[i])
        assert math.isclose(peak[i],stat["sampled_peak_cms"]) and peak[0]==datetime.fromisoformat(stat["sampled_peak_utc"])
        if i>1:
            err=[z[i]-z[1] for z in common]
            assert math.isclose(mean(map(abs,err)),stat["mae_cms"],abs_tol=1e-10)
            assert math.isclose(mean(err),stat["signed_bias_cms"],abs_tol=1e-10)
            assert (peak[0]-max(common,key=lambda r:r[1])[0])/hour==stat["sampled_peak_timing_error_hours"]
print(json.dumps({"verified_join_slots":len(rows),"verified_common_slots":sum(s["common"] for s in o["sites"].values()),
                  "verified_mae_and_bias_pairs":4,"verified_peaks":6,"stations":2},sort_keys=True))
