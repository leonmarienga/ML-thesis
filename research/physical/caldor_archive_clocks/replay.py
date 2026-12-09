import json
from datetime import date
from decimal import Decimal
from pathlib import Path
r=json.loads(Path(__file__).with_name("records.json").read_text())
b=r["bulletins"]
def key(row):
    return date.fromisoformat(row["key"][4:12]).isoformat()
def cover(row):
    return row["cover"]
lags=[(date.fromisoformat(cover(x))-date.fromisoformat(key(x))).days for x in b]
out={}
for t in ("2021-08-20","2021-08-27","2021-08-31","2021-09-27","2021-09-30"):
    k=sorted((x for x in b if key(x)<=t), key=key)
    c=sorted((x for x in b if cover(x)<=t), key=cover)
    out[t]={"key_ids":[x["id"] for x in k],"cover_ids":[x["id"] for x in c],
            "false_key_ids":[x["id"] for x in k if cover(x)>t],
            "key_latest_acres":k[-1]["size"] if k else None,
            "cover_latest_acres":c[-1]["size"] if c else None,
            "verified_receipt_ids":[]}
f=r["wfigs"]; ca=r["calfire"]; assert f["incident_size"]==ca["displayed_acres"]
assert lags==[31]*6
assert not any(r["availability"].values())
print(json.dumps({"cover_lag_over_key_days":lags,"cutoffs":out,
    "incident_minus_gis_acres":str(Decimal(f["incident_size"])-Decimal(f["gis_acres"])),
    "incident_minus_geodesic_acres":str(Decimal(f["incident_size"])-Decimal(f["geodesic_acres"])),
    "containment_date_display_gap_days":(date.fromisoformat(ca["displayed_containment_date"])-
                                        date.fromisoformat(f["displayed_containment_date"])).days},indent=2))
