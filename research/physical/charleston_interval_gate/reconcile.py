"""Reconcile verified Charleston products; flagged episodes do not get a peak score."""
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sys

p=Path(sys.argv[1])
locks=dict((line.split()[1],line.split()[0]) for line in (p/"INPUTS.sha256").read_text().splitlines())
start={"matthew":"2016-10-08","idalia":"2023-08-30"}
def read(ep,product,step):
    filename=f"{ep}_{product}.json"
    raw=(p/filename).read_bytes()
    assert sha256(raw).hexdigest()==locks[filename]
    r=json.loads(raw)
    assert r["metadata"]==dict(id="8665530",name="Charleston",lat="32.7808",lon="-79.9236")
    anchor=datetime.fromisoformat(start[ep]).replace(tzinfo=timezone.utc)
    expected=[(anchor+timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M") for i in range(0,2880,step)]
    assert [x["t"] for x in r["data"]]==expected
    flagged={}
    v={}
    for x in r["data"]:
        f=x["f"].split(",")
        assert len(f)==(4 if step==6 else 2) and all(k in {"0","1"} for k in f)
        if step==6:
            assert x["q"]=="v"
        val=Decimal(x["v"])
        assert val.is_finite()
        if set(f)!={"0"}:
            flagged[x["t"]]=x["f"]
        v[x["t"]]=val
    return v,flagged
def peak(rows):
    mx=max(rows.values())
    return dict(height_m=str(mx),times_utc=[k for k,y in rows.items() if y==mx])
out={}
for ep in start:
    fine,ff=read(ep,"water_level",6)
    hour,hf=read(ep,"hourly_height",60)
    keys=[k for k in hour if k not in ff and k not in hf]
    bad=[dict(time_utc=k,hourly_m=str(hour[k]),six_minute_m=str(fine[k])) for k in keys if hour[k]!=fine[k]]
    r=dict(six_rows=len(fine),hour_rows=len(hour),six_flags=ff,hour_flags=hf,unflagged_keys=len(keys),exact_unflagged=len(keys)-len(bad),mismatches=bad)
    if ff or hf:
        r.update(status="blocked_flagged_support")
    else:
        a,b=peak(fine),peak(hour)
        phases={m:peak({k:y for k,y in fine.items() if int(k[-2:])==m}) for m in range(0,60,6)}
        r.update(status="complete",six_peak=a,hour_peak=b,peak_difference_m=str(Decimal(a["height_m"])-Decimal(b["height_m"])),phase_peaks=phases)
    out[ep]=r
print(json.dumps(out,sort_keys=True,indent=2))
