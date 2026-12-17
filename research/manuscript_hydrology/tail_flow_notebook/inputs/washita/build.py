"""Fixed short-horizon increment transfer on an already examined streamflow episode."""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import math, csv, hashlib, sys

path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()==Path("INPUT.sha256").read_text().strip()
a,up,b,dn=path.read_text().splitlines()
assert (a,b)==("07327447","07327550")
def vals(raw,missing):
    vv=[]
    for tok in raw.split():
        v,_,n=tok.partition("*")
        vv += [float(v)]*int(n or 1)
    return dict(zip((i for i in range(289) if i not in missing),vv,strict=True))
u,d=vals(up,()),vals(dn,(114,115))
names=["persistence","local_trend","upstream_unit","upstream_sqrt_area","upstream_area"]
ratio=232/62.3
def clock(t):
    return (datetime(1992,6,5,tzinfo=timezone.utc)+timedelta(minutes=15*t)).isoformat()
with open("PREDICTIONS.csv","w",newline="") as led, open("RESULTS.csv","w",newline="") as res:
    w=csv.writer(led,lineterminator="\n")
    o=csv.writer(res,lineterminator="\n")
    w.writerow(["delay_h","horizon_h","decision_utc","latest_measurement_utc","target_utc","target_cfs",*names])
    o.writerow(["delay_h","horizon_h","rule","matched","excluded_missing","mae_cfs","rmse_cfs","bias_cfs","max_abs_cfs"])
    for delay in (0,4,12):
        for h in (4,12,24):
            statuses={n:[] for n in names}
            excluded=0
            for t in range(delay+h,289-h):
                s=t-delay
                if any(i not in d for i in (s,s-h,t+h)):
                    excluded+=1
                    continue
                base=d[s]; du=u[s]-u[s-h]
                pred=[max(0,v) for v in (base, 2*base-d[s-h],base+du,base+du*math.sqrt(ratio),base+du*ratio)]
                y=d[t+h]
                w.writerow([delay//4,h//4,clock(t),clock(s),clock(t+h),y,*[f"{v:.9f}" for v in pred]])
                for name,v in zip(names,pred,strict=True):
                    statuses[name].append(v-y)
            for name,e in statuses.items():
                n=len(e)
                mm=[sum(map(abs,e))/n,math.sqrt(sum(v*v for v in e)/n),sum(e)/n,max(map(abs,e))]
                o.writerow([delay//4,h//4,name,n,excluded,*[f"{v:.9f}" for v in mm]])
