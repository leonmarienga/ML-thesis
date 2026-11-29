"""Verify two already-published discovery stations. Not a holdout."""
import csv, hashlib, io, json, math, sys
from pathlib import Path
EVENT = "EMSC-20161030_0000029"
PUBLISHED = {"AMT": (521.6,393.6), "NRC": (476.4,365.1)}
def check(path):
    raw = path.read_bytes()
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig")),delimiter=";"))
    if len(rows)!=2 or {r["station_code"] for r in rows}!=PUBLISHED.keys():
        raise ValueError("expected two exact station rows")
    result={}
    for r in rows:
        if None in r or (r["esm_event_id"],r["network_code"],r["channel_code"],r["u_channel_code"],r["v_channel_code"]) != (EVENT,"IT","HG","E","N"):
            raise ValueError("unexpected identifiers")
        u,v=map(float,(r["u_pga"],r["v_pga"]))
        a,b=map(float,(r["u_azimuth_deg"],r["v_azimuth_deg"]))
        if not (math.isfinite(u) and math.isfinite(v) and u>0 and v>0 and abs((a-b+180)%360-180)==90):
            raise ValueError("component values or azimuth separation failed")
        station=r["station_code"]; published=PUBLISHED[station]
        gm=math.sqrt(u*v); paper=math.sqrt(math.prod(published))
        if any(abs(x-y)>0.050001 for x,y in zip((u,v),published)):
            raise ValueError("published precision mismatch")
        result[station]={"u":u,"v":v,"GM_cm_s2":gm,"GM_g":gm/980.665,"paper_GM_cm_s2":paper,
                         "relative_percent":100*(gm/paper-1),"azimuths":[a,b],
                         "inclinations":[float(r["u_inclination_deg"]),float(r["v_inclination_deg"])],
                         "Rjb_km":float(r["jb_dist"]),"Vs30_m_s":float(r["vs30_m_s"]),"RotD50_cm_s2":float(r["rotd50_pga"]),
                         "quality":r["quality_class"],"location_code":r["location_code"]}
    return {"event":EVENT,"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"discovery_stations":result}
if __name__=="__main__":
    print(json.dumps(check(Path(sys.argv[1])),indent=2,sort_keys=True))
