"""Independent analytical oracle in integer cubic metres."""
import csv, hashlib, json, sys
from collections import defaultdict
from pathlib import Path

out=Path(sys.argv[1]);home=Path(__file__).resolve().parent
s=json.loads((out/"summary.json").read_text())
assert s["protocol_sha256"]==hashlib.sha256((home/"PROTOCOL.md").read_bytes()).hexdigest()
assert (s["cell_area_km2"],s["basin_area_km2"],s["interval_hours"],s["cell_hour_mass_and_cap_checks"])==(1,4,1,240)
names=("uniform_active_control","uniform_subthreshold_control","alternating_concentration",
       "aligned_with_low_capacity","aligned_with_high_capacity")
modes=("local","mean_rain_local_cap","mean_rain_mean_cap")
# Per-hour, whole-basin potential-excess volume calculated by hand.
oracle=dict(zip(names,[(4000,4000,4000),(0,0,0),(6000,0,0),(12000,4000,0),(0,4000,0)],strict=True))
keyset=set();tot=defaultdict(lambda:[0,0,0]);raw=defaultdict(lambda:[0,0])
with (out/"cell_ledger.csv").open(newline="",encoding="utf-8") as f:
    for d in csv.DictReader(f):
        a,b,h,c=d["case"],d["method"],int(d["hour"]),int(d["cell"])
        assert a in names and b in modes and 1<=h<=4 and 1<=c<=4
        key=(a,b,h,c);assert key not in keyset;keyset.add(key)
        r,k,i,q=[int(d[n])*1000 for n in ("rain_mm","cap_mm","infiltration_mm","runoff_potential_mm")]
        position=((h%2==1)==(c<=2))
        rain=4000 if b!=modes[0] or a in names[:2] else 8000*int(position!=(a==names[-1]))
        cap=3000 if a==names[0] else (5000 if b==modes[2] or a in names[1:3] else (2000 if position else 8000))
        assert (r,k)==(rain,cap),key
        if r>k: assert i==k and q==r-k
        else: assert i==r and q==0
        assert i+q==r
        for j,v in enumerate((r,i,q)): tot[a,b,h][j]+=v
        if b==modes[0]:
            raw[a,c][0]+=r;raw[a,c][1]+=k
assert len(keyset)==240 and len(tot)==60
assert all(v[0]==16000 for v in raw.values())
assert all(raw[names[-2],c]==raw[names[-1],c]==[16000,20000] for c in range(1,5))
seen=set()
for row in s["summaries"]:
    a,b=row["case"],row["method"];assert (a,b) not in seen;seen.add((a,b))
    steps=[tot[a,b,h] for h in range(1,5)]
    for r,i,q in steps: assert r==16000 and q==oracle[a][modes.index(b)] and r==i+q
    rv,iv,qv=map(sum,zip(*steps))
    assert (rv,iv,qv)==tuple(row[n] for n in ("gross_basin_m3","infiltration_basin_m3","runoff_potential_basin_m3"))
    assert tuple(x//4000 for x in (rv,iv,qv))==tuple(int(row[n]) for n in ("gross_basin_mm","infiltration_basin_mm","runoff_potential_basin_mm"))
    assert (qv-4*oracle[a][0])//4000==int(row["delta_runoff_vs_local_basin_mm"])
    for value,(_,_,q) in zip(row["hourly_runoff_potential_basin_mm"],steps,strict=True):
        num,sep,den=value.partition("/")
        assert 4000*int(num)==q*(int(den) if sep else 1)
assert len(seen)==15
print("PASS: independent integer-volume oracle; 240 cell-hour rows, 60 hourly closures, 15 event ledgers.")
