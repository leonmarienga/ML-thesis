"""Independently audit printed output and resolution/time-step sensitivity."""
from collections import defaultdict
from decimal import Decimal as D
import csv
import json
from pathlib import Path

CONFIGS=(("2","0.4"),("2","0.2"),("10","1.0"),("10","0.5"))

def closure(name):
    dx,dt=name
    with open(f"run-{dx}-{dt}.csv",newline="") as f:
        data=list(csv.DictReader(f))
    assert [int(x["minute"]) for x in data]==list(range(1201))
    def area(key):
        return [D(x[key]) for x in data]
    v=area("volume_m3"); flux=area("left_exchange_m3")
    h=area("stage_boundary_m")
    for t,z in [(0,"9.70"),(5,"9.70"),(60,"10.35"),(660,"10.35"),(720,"9.70"),(1200,"9.70")]:
        assert h[t]==D(z)
    r=max(abs(V-v[0]-Q) for V,Q in zip(v,flux))
    largest=max(area("max_residual_m3"))
    assert r<D("0.000001") and largest<D("0.000001")
    assert min(area("minimum_h_m"))>=D("-0.000000000011") and min(v)>0
    wet=[next(i for i,x in enumerate(data) if x[f"point{p}_stage_m"]) for p in (400,600)]
    fstage=[D(data[-1][f"point{p}_stage_m"]) for p in (400,600)]
    hold=[D(data[660][f"point{p}_stage_m"]) for p in (400,600)]
    assert all(D("10.24")<=x<=D("10.27") for x in fstage)
    assert all(D("10.34")<=x<=D("10.36") for x in hold) and v[660]>v[-1]>v[0]
    return data,{"initial_volume_m3":str(v[0]),"final_volume_m3":str(v[-1]),
                  "final_left_net_input_m3":str(flux[-1]),"final_levels_m":list(map(str,fstage)),
                  "at_minute_660_levels_m":list(map(str,hold)),"first_saved_wet_minute":wet,
                  "point_index_rule":"floor x/dx; cell center lies dx/2 to its right",
                  "max_substep_reported_residual_m3":str(largest),"max_printed_balance_difference_m3":str(r),
                  "limited_cell_substeps":int(data[-1]["limited_cell_steps"])}

def main():
    runs={}
    files={}
    for c in CONFIGS:
        k="-".join(c)
        files[k],runs[k]=closure(c)
    compare={}
    for name,a,b in [("2m_timestep","2-0.4","2-0.2"),("10m_timestep","10-1.0","10-0.5"),
                     ("primary_resolution","2-0.4","10-1.0")]:
        r,s=files[a],files[b]
        joint=defaultdict(list)
        for x,y in zip(r,s):
            for p in (400,600):
                k=f"point{p}_stage_m"
                if x[k] and y[k]:
                    joint[p].append(abs(D(x[k])-D(y[k])))
        compare[name]={"four_time_steps_all_prespecified":True,
                       "abs_final_volume_difference":str(abs(D(r[-1]["volume_m3"])-D(s[-1]["volume_m3"]))),
                       "max_jointly_wet_point_stage_difference":{str(k):str(max(w)) for k,w in joint.items()},
                       "jointly_wet_timestamps":{str(k):len(w) for k,w in joint.items()}}
    print(json.dumps(dict(runs=runs,comparisons=compare),indent=2,sort_keys=True))

if __name__=="__main__":
    main()
