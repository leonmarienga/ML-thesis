"""Count only metadata support; not a tectonic classification or final eligibility."""
import csv, hashlib, io, json, math, sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from query import FIELDS, WINDOWS, url

EVENT = ("event_time","ev_nation_code","ev_latitude","ev_longitude","ev_depth_km","mw","mw_ref","fm_type_code","fm_ref","usgs_event_id")
def number(s):
    try:
        x=float(s)
        return x if math.isfinite(x) else None
    except (TypeError,ValueError): return None
def bounded(s,lo,hi):
    x=number(s)
    return x is not None and lo <= x <= hi
def distance(a,b):
    p,q=map(math.radians,(a[1],b[1]))
    d=math.radians(a[2]-b[2])
    h=math.sin((p-q)/2)**2+math.cos(p)*math.cos(q)*math.sin(d/2)**2
    return 12742*math.asin(math.sqrt(min(1,max(0,h))))
def main(root):
    events, meta, support, receipts = {}, {}, defaultdict(Counter), {}
    sizes=Counter()
    for first,last in WINDOWS:
        stem=f"{first}-{last}"
        raw=(root/f"{stem}.csv").read_bytes()
        reader=csv.DictReader(io.StringIO(raw.decode("utf-8-sig")),delimiter=";")
        if len(reader.fieldnames or [])!=len(FIELDS) or set(reader.fieldnames or [])!=set(FIELDS):
            raise ValueError(f"unexpected metadata schema: {stem}: {reader.fieldnames}")
        rows=0
        for r in reader:
            if None in r or any(v is None for v in r.values()): raise ValueError("malformed CSV")
            k=r["esm_event_id"]
            if not k: raise ValueError("missing event identifier")
            rows+=1
            em=tuple(r[f] for f in EVENT)
            if meta.setdefault(k,em)!=em: raise ValueError(f"conflicting event metadata: {k}")
            t=datetime.fromisoformat(r["event_time"].replace("Z","+00:00")).replace(tzinfo=None)
            if not first<=t.year<=last: raise ValueError(f"unexpected time {t}")
            if bounded(r["ev_latitude"],-90,90) and bounded(r["ev_longitude"],-180,180):
                events[k]=(t,float(r["ev_latitude"]),float(r["ev_longitude"]))
            if not (k in events and bounded(r["mw"],5,7.8) and r["mw_ref"] and bounded(r["ev_depth_km"],0,35)
                    and r["fm_type_code"] in ("NF","TF","SS","O") and r["fm_ref"]
                    and r["source_segment_id_jb_dist"] and bounded(r["jb_dist"],1,80)
                    and bounded(r["preferred_vs30_m_s"],180,1300) and r["quality_class"].upper() in ("GOOD","BEST")
                    and r["processing_status"].lower()=="processed" and r["network_code"] and r["station_code"]): continue
            # Provisional support only: no interpretation of undocumented inclination encoding.
            if not (r["u_channel_code"] and r["v_channel_code"] and r["u_channel_code"]!=r["v_channel_code"]): continue
            u,v=number(r["u_azimuth_deg"]),number(r["v_azimuth_deg"])
            if u is None or v is None or abs(abs((u-v+180)%360-180)-90)>5: continue
            sizes[stem]+=1
            support[k][(r["network_code"],r["station_code"])]+=1
        receipts[stem]={"url":url(first,last),"rows":rows,"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    ordered=sorted(events,key=events.get)
    p={k:k for k in ordered}
    def find(k):
        while k!=p[k]:
            p[k]=p[p[k]];k=p[k]
        return k
    start=0
    for i,k in enumerate(ordered):
        a=events[k]
        while a[0]-events[ordered[start]][0]>timedelta(days=30): start+=1
        for j in range(start,i):
            h=ordered[j]
            if distance(a,events[h])<=75: p[find(k)]=find(h)
    groups=defaultdict(list)
    for k in ordered: groups[find(k)].append(k)
    out={n:Counter() for n in receipts}
    for n,c in out.items(): c["provisional_rows_before_station_dedup"]=sizes[n]
    for group in groups.values():
        # Conservatively exclude the published discovery sequence, including 2017.
        if any(datetime(2016,8,24)<=events[k][0]<datetime(2018,1,1) and distance(events[k],(None,42.84,13.11))<=150 for k in group):
            continue
        y0,y1=events[group[0]][0].year,events[group[-1]][0].year
        window=next((f"{a}-{b}" for a,b in WINDOWS if a<=y0<=y1<=b),None)
        if window is None: continue
        ev=[k for k in group if sum(n==1 for n in support[k].values())>=5]
        if ev:
            out[window]["candidate_groups"]+=1
            out[window]["candidate_events"]+=len(ev)
            out[window]["unambiguous_station_rows"]+=sum(sum(n==1 for n in support[k].values()) for k in ev)
    return {"exports":receipts,"provisional_counts":out,"events_with_coordinates":len(events),"unique_events":len(meta),
            "note":"Processed ESM exports only. Groups could be linked by unobserved events or catalogue sequence membership. No outcomes requested."}

if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True))
