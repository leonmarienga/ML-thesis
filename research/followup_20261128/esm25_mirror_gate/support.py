"""Provisional metadata support only, not a confirmation cohort."""
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
import csv, json, math, sys
from project import FIELDS
WINDOWS=((2000,2017),(2018,2020),(2021,2024))
def parse(v):
    try:
        f=float(v)
        return f if math.isfinite(f) else None
    except (ValueError,TypeError): return None
def present(v):
    return v.strip().lower() not in ('','nan','none','null','na','-')
def valid(row, field, a,b):
    v=parse(row[field])
    return v is not None and a<=v<=b
def dist(a,b):
    p,q=map(math.radians,(a[1],b[1]))
    dx=math.radians(a[2]-b[2])
    v=math.sin((p-q)/2)**2+math.cos(p)*math.cos(q)*math.sin(dx/2)**2
    return 12742*math.asin(math.sqrt(min(1,max(0,v))))
def counts(path):
    e,c={},defaultdict(lambda:defaultdict(list))
    missing=Counter(); ladder=defaultdict(Counter)
    with path.open(newline="") as f:
        reader=csv.DictReader(f)
        if reader.fieldnames!=FIELDS: raise ValueError("metadata-only projection required")
        for r in reader:
            if None in r or any(v is None for v in r.values()): raise ValueError("bad projected row")
            k=r["source_esm_id"]
            if not (present(k) and valid(r,"source_latitude_deg",-90,90) and valid(r,"source_longitude_deg",-180,180)):
                missing["event_location_or_key"]+=1; continue
            t=datetime.fromisoformat(r["source_esm_origin_time"].replace("Z","+00:00"))
            if t.tzinfo is not None: t=t.astimezone(timezone.utc).replace(tzinfo=None)
            key=(t,float(r["source_latitude_deg"]),float(r["source_longitude_deg"]))
            if e.setdefault(k,key)!=key: raise ValueError("conflicting event origin metadata")
            w=next((f"{a}-{b}" for a,b in WINDOWS if a<=t.year<=b),None)
            q=ladder[w or "other"]
            stages = [
              ("all_rows_with_origin", True),
              ("preferred_mw_depth_and_mechanism", valid(r,"source_magnitude_mw",5,7.8) and present(r["source_magnitude_mw_ref"]) and valid(r,"source_depth_km",0,35) and r["source_fm_type_code"] in ("NF","TF","SS","O") and present(r["source_fm_ref"])),
              ("rjb_in_range", valid(r,"path_jb_dist_km",1,80)),
              ("source_segment_reference", present(r["source_segment_id"]) and present(r["source_segment_geometry_ref"])),
              ("site_and_processed_metadata", valid(r,"station_preferred_vs30_mps",180,1300) and present(r["station_network_code"]) and present(r["station_code"]) and r["trace_processing_status"].strip().lower()=="processed")]
            for stage,keep in stages:
                if not keep: break
                q[stage]+=1
            else:
                keep=True
            if not keep: continue
            u,v=map(lambda x:parse(r[x]),("trace_u_azimuth_deg","trace_v_azimuth_deg"))
            prelim=all(present(r[s]) for s in ("trace_u_channel_code","trace_v_channel_code"))
            prelim &= r["trace_u_channel_code"]!=r["trace_v_channel_code"]
            prelim &= u is not None and v is not None and abs(abs((u-v+180)%360-180)-90)<=5
            c[k][(r["station_network_code"],r["station_code"])].append((prelim,valid(r,"station_vs30_mps",180,1300)))
    order=sorted(e,key=e.get)
    par={k:k for k in order}
    def find(k):
        while par[k]!=k:
            par[k]=par[par[k]]
            k=par[k]
        return k
    start=0
    for i,k in enumerate(order):
        while e[k][0]-e[order[start]][0]>timedelta(days=30): start+=1
        for a in order[start:i]:
            if dist(e[k],e[a])<=75: par[find(k)]=find(a)
    comps=defaultdict(list)
    for k in order: comps[find(k)].append(k)
    out={}
    for a,b in WINDOWS:
        out[f"{a}-{b}"]={k:dict(groups=0,events=0,unambiguous_station_rows=0) for k in ("geometry_site_only","orthogonal_azimuth_proxy","proxy_and_measured_vs30")}
    for comp in comps.values():
        if any(datetime(2016,8,24)<=e[k][0]<datetime(2018,1,1) and dist(e[k],(None,42.84,13.11))<=150 for k in comp): continue
        a,b=e[comp[0]][0].year,e[comp[-1]][0].year
        w=next((f"{x}-{y}" for x,y in WINDOWS if x<=a<=b<=y),None)
        if w is None: continue
        for idx,(name,stats) in enumerate(out[w].items()):
            sizes=[]
            for k in comp:
                rows=[pair[0] for pair in c[k].values() if len(pair)==1]
                size=sum(idx==0 or (orient and (idx==1 or measured)) for orient,measured in rows)
                if size>=5: sizes.append(size)
            stats["groups"]+=bool(sizes)
            stats["events"]+=len(sizes)
            stats["unambiguous_station_rows"]+=sum(sizes)
    return {"projected_events_with_origin":len(e),"groups_before_support_and_window_masks":len(comps),"missing_record_fields":missing,"row_cascade_before_group_masks":ladder,"provisional_windows":out,"independently_verified_orientation_groups":None}
if __name__=="__main__":
    print(json.dumps(counts(Path(sys.argv[1])),indent=2,sort_keys=True))
