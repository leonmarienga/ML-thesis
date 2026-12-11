"""Normalize publication and impact clocks; do not infer recipient receipt."""
import csv
from datetime import datetime,timezone,timedelta
import json
from pathlib import Path

with Path("CLOCKS.csv").open() as f:
    rows={r["id"]:r for r in csv.DictReader(f)}
offset={"CST":-6,"CDT":-5}
ts={k:datetime.fromisoformat(r["local"]).replace(tzinfo=timezone(timedelta(hours=offset[r["zone"]]))).astimezone(timezone.utc)
    for k,r in rows.items()}
assert len(ts)==12

def delta(a,b):
    assert rows[a]["episode"]==rows[b]["episode"]
    return int((ts[b]-ts[a]).total_seconds()//60)

def nominal(k,target):
    t=datetime.fromisoformat(rows[k]["nominal_end_utc"])
    return ts[k]<=ts[target]<t

matching={
    "Moore_2013":{"touchdown":delta("M24","M_start"),"reported_city_impact":delta("M24","M_city")},
    "Joplin_2011":{"touchdown":delta("J31","J_start"),"reported_city_entry":delta("J31","J_city")},
}
x={
    "utc":{k:t.isoformat(timespec="minutes") for k,t in ts.items()},
    "first_matched_issue_leads_minutes":matching,
    "moore_initial_nominal_validity_at_reported_city_impact":nominal("M24","M_city"),
    "moore_successor_nominal_validity_at_reported_city_impact":nominal("M26","M_city"),
    "moore_nominal_window_overlap_minutes":int((datetime.fromisoformat(rows["M24"]["nominal_end_utc"])-ts["M26"]).total_seconds()//60),
    "moore_emergency_issue_relative_to_reported_city_impact_minutes":delta("M26","M_city"),
    "joplin_invalid_other_cell_lead_to_city_entry_minutes":delta("J30","J_city"),
    "joplin_siren_activation_to_suburbs_minutes_not_receipt":delta("J_siren","J_city"),
    "bulletin_after_stated_observation_minutes_Moore":delta("M24_report","M24_update"),
    "bulletin_after_touchdown_minutes_Joplin":delta("J_start","J_confirm"),
    "receipt_verified":False
}
print(json.dumps(x,indent=2,sort_keys=True))
