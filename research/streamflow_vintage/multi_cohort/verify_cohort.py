"""Independent roster, raw identity, join/eligibility and score receipt checks."""
import csv
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
from statistics import mean
import struct
import sys

import zstandard

root=Path(sys.argv[1]);out=Path(sys.argv[2]);here=Path(sys.argv[3])
r=json.loads((out/"cohort_results.json").read_bytes())
idx=json.loads((here/"cohort_index.json").read_bytes())
with (out/"cohort_hydrographs.csv").open(newline="") as f:
    rows=list(csv.DictReader(f))
episodes=r['episodes']
assert len(rows)==len({(x["episode"],x["time_utc"]) for x in rows})==1152
assert set(episodes)=={"CO2013","AR2019","IDA2021","KY2022"}
hours=timedelta(hours=1)
convert=lambda x:float(x) if x else None
for key,p in r['model_input_objects'].items():
    raw=root/'coarse'/(key.replace('/','-')+'.zst')
    assert raw.stat().st_size==p['size_bytes']
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==p['sha256']
num=0
meta=json.loads((root/'nwm-zmetadata.json').read_bytes())['metadata']
epoch=datetime.fromisoformat(meta["time/.zattrs"]["units"].split(" since ")[1]+"+00:00")
v_scale=meta["streamflow/.zattrs"]["scale_factor"]
d=zstandard.ZstdDecompressor()
for ep,m in episodes.items():
    case=idx[ep]
    pos=case["archive_matches"][0]
    gage=m["gauge"]
    start=datetime.fromisoformat(case['score_start_utc'])
    col=pos["index"]%30000
    decoded={}
    for k in case["time_chunks"]:
        fname=root/"coarse"/f"streamflow-{k}.{pos['feature_chunk']}.zst"
        if not fname.is_file():continue
        q=d.decompress((root/"coarse"/f"time-{k}.zst").read_bytes(),max_output_size=672*8)
        z=d.decompress(fname.read_bytes(),max_output_size=672*30000*4)
        for j in range(672):
            t=epoch+struct.unpack_from("<q",q,j*8)[0]*hours
            v=struct.unpack_from("<i",z,(j*30000+col)*4)[0]
            if v!=-999900:decoded[t]=v*v_scale
    obs={}
    if "usgs_receipt" in m:
        obsfile=root/"usgs"/(gage+".json")
        assert hashlib.sha256(obsfile.read_bytes()).hexdigest()==m["usgs_receipt"]["sha256"]
        for row in json.loads(obsfile.read_bytes())["features"]:
            t=datetime.fromisoformat(row["properties"]["time"])
            if t==t.replace(minute=0,second=0,microsecond=0):
                obs.setdefault(t,[]).append(row["properties"])
    def get(t):
        a=obs.get(t,[])
        if len(a)!=1 or a[0]['approval_status']!='Approved':return None
        try:v=float(a[0]['value'])
        except (TypeError,ValueError):return None
        return (v,a[0]['qualifier']) if math.isfinite(v) and v>=0 else None
    group=[x for x in rows if x['episode']==ep]
    assert len(group)==288 and all(x['gage']==gage for x in group)
    common=[]
    for j,x in enumerate(group):
        t=start+j*hours; assert datetime.fromisoformat(x['time_utc'])==t
        if any(s.startswith('NWM:') for s in m['source_issues']):assert not x["nwm_cms"]
        else:assert convert(x['nwm_cms'])==decoded.get(t)
        for lag,k,unit in [(0,"obs_cfs","obs_cms"),(24,"lag24_cfs","persistence_cms")]:
            a=get(t-lag*hours);qual=x['lag_qualifier' if lag else 'obs_qualifier']
            if a is None:assert not x[k] and not x[unit] and not qual
            else: assert convert(x[k])==a[0] and convert(x[unit])==a[0]*.028316846592 and json.loads(qual)==a[1]
        vals=tuple(convert(x[s]) for s in ['obs_cms','nwm_cms','persistence_cms'])
        ok=all(a is not None for a in vals)
        assert (x['common']=="True")==ok
        if ok:common.append((t,*vals))
    days=len({x[0].date() for x in common})
    assert len(common)==m["common"] and days==m["common_days"]
    won=len(common)>=231 and days==12 and not m["source_issues"]
    assert (m["score_status"]=="scored")==won and (m["metrics"] is not None)==won
    if won:
        num+=1
        p=max(common,key=lambda x:x[1])
        for j,a in [(2,"nwm"),(3,"persistence")]:
            e=[x[j]-x[1] for x in common];s=m["metrics"][a];v=max(common,key=lambda x:x[j])
            assert math.isclose(mean(map(abs,e)),s['mae_cms']) and math.isclose(mean(e),s['signed_bias_cms'])
            assert datetime.fromisoformat(s['sampled_peak_utc'])==v[0] and s['sampled_peak_cms']==v[j]
            assert s['peak_timing_error_hours']==(v[0]-p[0])/hours
print(json.dumps({"verified_roster_hours":len(rows),"verified_stations":len(episodes),"verified_scored_episodes":num},sort_keys=True))
