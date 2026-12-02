"""Exact-rational calculation for the pre-specified fictional RQ2 design."""
import csv, hashlib, json, sys
from fractions import Fraction as F
from pathlib import Path

home=Path(__file__).resolve().parent
ph=hashlib.sha256((home/"PROTOCOL.md").read_bytes()).hexdigest()
assert ph==(home/"protocol.sha256").read_text().split()[0]
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False)
A,B=(8,8,0,0),(0,0,8,8)
U,M,N=((4,)*4,)*4,(A,B,A,B),(B,A,B,A)
C,D=(2,2,8,8),(8,8,2,2)
K=(C,D,C,D)
cases=(
    ("uniform_active_control",U,((3,)*4,)*4),
    ("uniform_subthreshold_control",U,((5,)*4,)*4),
    ("alternating_concentration",M,((5,)*4,)*4),
    ("aligned_with_low_capacity",M,K),
    ("aligned_with_high_capacity",N,K),
)
methods=("local","mean_rain_local_cap","mean_rain_mean_cap")
def mean(values): return sum(map(F,values))/len(values)
def volume(basin_mm):
    x=basin_mm*4000
    assert x.denominator==1
    return x.numerator
ledger=[];summaries=[]
for case,rain,caps in cases:
    assert [sum(col) for col in zip(*rain)]==[16]*4
    assert [mean(row) for row in rain]==[4]*4
    for mode in methods:
        hour_r=[];hour_i=[];hour_q=[]
        for h,(r,k) in enumerate(zip(rain,caps,strict=True),1):
            a=list(map(F,r)) if mode=="local" else [mean(r)]*4
            b=[mean(k)]*4 if mode=="mean_rain_mean_cap" else list(map(F,k))
            assert sum(a)==sum(r)
            inf=[];exc=[]
            for c,(p,cap) in enumerate(zip(a,b,strict=True),1):
                i=min(p,cap);q=p-i
                assert 0<=i<=cap and q>=0 and p==i+q
                inf.append(i);exc.append(q)
                ledger.append(dict(case=case,method=mode,hour=h,cell=c,rain_mm=str(p),cap_mm=str(cap),
                                   infiltration_mm=str(i),runoff_potential_mm=str(q)))
            hour_r.append(mean(a));hour_i.append(mean(inf));hour_q.append(mean(exc))
        rm,im,qm=map(sum,(hour_r,hour_i,hour_q))
        assert rm==16 and rm==im+qm
        if mode=="local": local=qm
        summaries.append(dict(case=case,method=mode,gross_basin_mm=str(rm),infiltration_basin_mm=str(im),
                              runoff_potential_basin_mm=str(qm),delta_runoff_vs_local_basin_mm=str(qm-local),
                              gross_basin_m3=volume(rm),infiltration_basin_m3=volume(im),
                              runoff_potential_basin_m3=volume(qm),hourly_runoff_potential_basin_mm=list(map(str,hour_q))))
assert len(ledger)==240
assert [s["runoff_potential_basin_mm"] for s in summaries[:6]]==["4"]*3+["0"]*3
with (out/"cell_ledger.csv").open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,list(ledger[0]),lineterminator="\n")
    writer.writeheader();writer.writerows(ledger)
meta=dict(protocol_sha256=ph,scope="fictional fixture; no authentic or funding outcomes",cell_area_km2=1,
          basin_area_km2=4,interval_hours=1,cell_hour_mass_and_cap_checks=len(ledger),summaries=summaries)
(out/"summary.json").write_text(json.dumps(meta,indent=2,allow_nan=False)+"\n",encoding="utf-8")
