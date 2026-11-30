"""Compare a locked multi-event retrospective model and persistence at exact UTC hours."""
import csv
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean
import sys

import numpy as np
import zstandard as zstd

PINS={'roster.csv':'0c6da999c67877823b0c22ce49543b1af2b917e8b65b086b502f283bca38d66d',
      'MULTI_EVENT_PROTOCOL.md':'687f9cdec6452c2adcf6c59e51d7a13bdd15ee0016824068051ec6233cfd9c04'}
CFS=.028316846592
H=timedelta(hours=1)
LAG=24*H
BASE="https://noaa-nwm-retrospective-3-0-pds.s3.amazonaws.com/CONUS/zarr/chrtout.zarr/"

def require(ok,msg):
    if not ok: raise ValueError(msg)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def packread(p,typ,shape):
    t=np.dtype(typ);n=math.prod(shape)
    if not p.is_file():raise FileNotFoundError(p.name)
    z=zstd.ZstdDecompressor().decompress(p.read_bytes(),max_output_size=n*t.itemsize)
    require(len(z)==n*t.itemsize,"Unexpected exact decode size")
    return np.frombuffer(z,dtype=t).reshape(shape)

def decode_for(root,case,meta,clock,reference,receipt):
    if len(case['archive_matches'])!=1: raise ValueError("No unique exact gage")
    if (case['current_nwps_crosscheck'] or {}).get('agrees') is False:raise ValueError("Reach mismatch")
    x=case['archive_matches'][0]
    idx=x["index"];fc=x["feature_chunk"]
    d=meta["streamflow/.zarray"]
    ct,cf=d['chunks']
    require(idx//cf==fc and meta['.zattrs']['model_configuration']=='retrospective' and d['dtype']=='<i4', "Archive config")
    origin=datetime.fromisoformat(clock["units"].split(" since ")[1]).replace(tzinfo=timezone.utc)
    attrs=meta["streamflow/.zattrs"]
    require(clock["calendar"]=="proleptic_gregorian" and clock["units"].startswith("hours since ")
            and attrs['units']=='m3 s-1' and attrs['_ARRAY_DIMENSIONS']==['time','feature_id'] and
            abs(attrs['scale_factor']-.01)<1e-9 and attrs['add_offset']==0 and attrs['missing_value']==d['fill_value']==-999900,
            "Archive units, clock, fill or scale")
    result={}
    for k in case['time_chunks']:
        px=root/'coarse'/f'time-{k}.zst'; py=root/'coarse'/f'streamflow-{k}.{fc}.zst'
        t=packread(px,'<i8',(ct,))
        require(np.array_equal(t,np.arange(k*ct,(k+1)*ct)),"Stored time differs from expected hour offsets")
        xv=packread(py,'<i4',(ct,cf))[:,idx%cf]
        require(np.all((xv>=0)|(xv==d['fill_value'])),"Negative flow sentinel mismatch")
        for key,p in [(f'time/{k}',px),(f'streamflow/{k}.{fc}',py)]:
            receipt[key]={"url":BASE+key,"size_bytes":p.stat().st_size,"sha256":digest(p)}
        for a,b in zip(t,xv):
            if b!=d['fill_value']:result[origin+int(a)*H]=int(b)*attrs['scale_factor']
    require((reference-origin)//H//ct==case["time_chunks"][0], "Wrong time chunk")
    return result

def usgs(path,g,start,end):
    if not path.is_file():raise FileNotFoundError(path.name)
    j=json.loads(path.read_bytes())
    rows=j['features']
    require(j["type"]=="FeatureCollection" and j["numberReturned"]==len(rows) and
            not any(x['rel']=='next' for x in j['links']),"USGS pagination or incorrect schema")
    matches=defaultdict(list);series=set()
    for row in rows:
        x=row["properties"];t=datetime.fromisoformat(x["time"])
        require(t.tzinfo is not None and start-LAG<=t<end and
            (x['monitoring_location_id'],x['parameter_code'],x['statistic_id'],x['unit_of_measure'])==('USGS-'+g,'00060','00011','ft^3/s'),
            "USGS response differs from locked scope")
        t=t.astimezone(timezone.utc)
        series.add(x['time_series_id'])
        if not(t.minute or t.second or t.microsecond):matches[t].append(x)
    require(len(series)<=1,"Multiple continuous measurement series")
    obs={}
    rejected=Counter()
    for t,v in matches.items():
        if len(v)!=1:rejected["ambiguous"]+=1;continue
        x=v[0]
        if x["approval_status"]!="Approved":rejected["not_approved"]+=1;continue
        try:value=float(x["value"])
        except (TypeError,ValueError):rejected["invalid_value"]+=1;continue
        if not math.isfinite(value) or value<0:rejected["invalid_value"]+=1;continue
        obs[t]=(value,x["qualifier"])
    return obs,{"raw_count":len(rows),"exact_hour_approved_including_lag":len(obs),
                "excluded_exact_hour":dict(rejected),"archive_response_clock_not_release":j["timeStamp"],"sha256":digest(path)}

def utc(t):
    return t.isoformat(timespec="seconds").replace("+00:00","Z")

def scores(rows):
    y=[r['obs_cms'] for r in rows]
    peak_y=max(rows,key=lambda t:t["obs_cms"])
    ans={'observed_sampled_peak_cms':peak_y["obs_cms"],"observed_sampled_peak_utc":peak_y["time_utc"]}
    for mode in ('nwm','persistence'):
        k=mode+'_cms';err=[x[k]-yy for x,yy in zip(rows,y)];peak=max(rows,key=lambda t:t[k])
        ans[mode]={"mae_cms":fmean(map(abs,err)),"signed_bias_cms":fmean(err),"sampled_peak_cms":peak[k],"sampled_peak_utc":peak["time_utc"],
                   "peak_timing_error_hours":(datetime.fromisoformat(peak["time_utc"])-datetime.fromisoformat(peak_y["time_utc"]))/H}
    ans['nwm_minus_persistence_mae_cms']=ans['nwm']['mae_cms']-ans['persistence']['mae_cms']
    return ans

def main():
    here=Path(sys.argv[1]);raw=Path(sys.argv[2]);out=Path(sys.argv[3])
    for k,h in PINS.items():require(digest(here/k)==h,k+" pin")
    with (here/'roster.csv').open(newline='') as f: roster=list(csv.DictReader(f))
    cases=json.loads((here/'cohort_index.json').read_bytes())
    meta=json.loads((raw/'nwm-zmetadata.json').read_bytes())['metadata']
    require(len(roster)==len(cases)==4 and {r['episode'] for r in roster}==set(cases),"Exact four-case roster")
    raw_receipts={}; summary={}; rows=[]
    for r in roster:
        episode=r['episode']; g=r['gauge'];c=cases[episode]
        require(all(c[k]==v for k,v in r.items()),"Index/roster mismatch")
        start=datetime.fromisoformat(r['score_start_utc']); end=datetime.fromisoformat(r['score_end_exclusive_utc'])
        status={"gauge":g,"expected":288, "source_issues":[]}
        obs={};sim={}
        try:sim=decode_for(raw,c,meta,meta['time/.zattrs'],start,raw_receipts)
        except (FileNotFoundError,ValueError,zstd.ZstdError) as e:status["source_issues"].append("NWM: "+str(e))
        try:obs,status["usgs_receipt"]=usgs(raw/'usgs'/(g+'.json'),g,start,end)
        except (FileNotFoundError,ValueError) as e:status["source_issues"].append("USGS: "+str(e))
        site=[]
        for i in range(288):
            t=start+i*H; yy=obs.get(t); ll=obs.get(t-LAG);nn=sim.get(t)
            a={"episode":episode,"gage":g,"time_utc":utc(t),"obs_cfs":yy[0] if yy else None,"lag24_cfs":ll[0] if ll else None,
               "obs_cms":yy[0]*CFS if yy else None,"persistence_cms":ll[0]*CFS if ll else None,"nwm_cms":nn,
               "obs_qualifier":json.dumps(yy[1]) if yy else None,"lag_qualifier":json.dumps(ll[1]) if ll else None,
               "common":yy is not None and ll is not None and nn is not None}
            site.append(a)
        pair=[r for r in site if r['common']]; days=len({r['time_utc'][:10] for r in pair})
        ok=len(pair)*5>=288*4 and days==12 and not status["source_issues"]
        status.update(common=len(pair), common_days=days,
                      current_obs=sum(x['obs_cms'] is not None for x in site),
                      current_model=sum(x['nwm_cms'] is not None for x in site),
                      score_status='scored' if ok else 'withheld_source_or_coverage', metrics=scores(pair) if ok else None)
        summary[episode]=status;rows.extend(site)
    out.mkdir()
    with (out/'cohort_hydrographs.csv').open('w',newline='') as f:
        d=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');d.writeheader();d.writerows(rows)
    (out/'cohort_results.json').write_text(json.dumps({"episodes":summary,"model_input_objects":raw_receipts,
        "source_metadata_sha256":digest(raw/'nwm-zmetadata.json'),"crosswalk_sha256":digest(here/'cohort_index.json'),
        "roster_protocol_sha256":PINS,"scope":"Purposive four independent event windows, no model fit, archived retrospective not operational."},
        sort_keys=True,indent=2,allow_nan=False)+"\n")
if __name__=='__main__':main()
