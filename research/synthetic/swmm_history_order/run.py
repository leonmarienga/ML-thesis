"""Controlled matched-summary SWMM simulations. No authentic outcome data."""
import hashlib
import importlib.util
from itertools import permutations
from datetime import datetime,timedelta
import json
import math
from pathlib import Path
import subprocess
import sys
from statistics import median

old,exe,dest=map(lambda p:Path(p).resolve(),sys.argv[1:])
def sha(f):
    with f.open('rb') as x:return hashlib.file_digest(x,'sha256').hexdigest()
assert sha(old)=="9cb12760ed1574b7125d3c07d0810e15f4dcbfaa41636f10fd901fd2f9f2abd2"
assert sha(exe)=="9d0c98cee0e76cfb2adac6b3464fca2b93015683a7d430e75c50768a5619c9f7"
spec=importlib.util.spec_from_file_location("prior",old)
prior=importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
assert subprocess.check_output([exe,"--version"],text=True).strip()=="5.2.4"
dest.mkdir()
cases=[(0,0,0),*permutations((6,12,22))]
settings=prior.SETTINGS
seen={}
checks={}
for case in cases:
    read={}
    for setting,(imperv,days) in settings.items():
        for mode in (0,1):
            for grid,(wet,route) in prior.STEPS.items():
                name=f"{setting}_{case[0]}-{case[1]}-{case[2]}_{mode}_{grid}"
                f=dest/(name+".inp"); g=dest/(name+".rpt")
                rows=[]
                for i in range(0,52*60+5,5):
                    t=datetime(2000,1,1)+timedelta(minutes=i)
                    lag=(prior.P-t).total_seconds()/60
                    v=next((2*depth for (depth,gap) in zip(case,(1200,780,420),strict=True) if gap<lag<=gap+30),0)
                    if mode and -30<lag<=0: v=36
                    rows.append((t,v))
                anc=[(t,v) for t,v in rows if prior.P-timedelta(days=1)<=t<prior.P]
                nz=[t for t,v in anc if v>0]
                assert not any(v for t,v in anc if t>=prior.P-timedelta(hours=6))
                chem=(sum(v for t,v in anc)/12,max(v for t,v in anc),
                       str(min(nz)) if nz else None,str(max(nz)) if nz else None)
                checks[case]=chem
                f.write_text(prior.TEMPLATE.format(name=name,wet=wet,route=route,imperv=imperv,days=days,rain="\n".join(f"STORM {d:%m/%d/%Y %H:%M} {v}" for d,v in rows)),encoding="ascii")
                assert sum(v for t,v in rows)/12==(0 if case==(0,0,0) else 40)+18*mode
                subprocess.run([exe,f,g],capture_output=True,check=True)
                vals,cont=prior.parse(g)
                assert abs(cont)<=1
                seen[case,setting,mode,grid]=(dict(vals),cont)
assert len({v for c,v in checks.items() if any(c)})==1
common=sorted(set.intersection(*(set(s) for s,c in seen.values())))
assert len(common)>=239
ledger=[]
sc={}
for (case,s,probe,h),(x,cont) in seen.items():
    v=[x[t] for t in common]
    assert min(v)>=0
    m=max(v)
    vol=(math.fsum(v)-(v[0]+v[-1])/2)*.06
    record=dict(order=case,setting=s,probe=probe,step=h,peak_Lps=m,volume_m3=round(vol,6),
                first_Lps=v[0],last_Lps=v[-1],continuity_percent=cont)
    sc[case,s,probe,h]=record
    ledger.append(record)
summ=[]
for s in settings:
    for grid in prior.STEPS:
        ps=[sc[c,s,1,grid] for c in cases if any(c)]
        np=[sc[c,s,0,grid] for c in cases if any(c)]
        a=min(p["peak_Lps"] for p in ps); b=max(p["peak_Lps"] for p in ps)
        vols=[p["volume_m3"] for p in ps]
        summ.append(dict(setting=s,step=grid,peak_range_Lps=[a,b],volume_range_m3=[min(vols),max(vols)],
          worst_case_point_lower_bound_Lps=(b-a)/2,no_probe_max_Lps=max(p["peak_Lps"] for p in np),
          dry_probe_peak_Lps=sc[cases[0],s,1,grid]["peak_Lps"],
          count_reaching_threshold={str(c):sum(p["peak_Lps"]>=c for p in ps) for c in (35,40,50)},
          opposite_orders_peak_Lps=[sc[c,s,1,grid]["peak_Lps"] for c in ((6,12,22),(22,12,6))]))
coarse_fine=max(abs(r["peak_Lps"]-sc[tuple(r["order"]),r["setting"],r["probe"],"coarse"]["peak_Lps"]) for r in ledger if r["step"]=="fine")
from itertools import combinations
rev=0
for s in settings:
    for c,d in combinations(cases[1:],2):
        sign=lambda g:sc[c,s,1,g]["peak_Lps"]-sc[d,s,1,g]["peak_Lps"]
        rev+=sign("fine")*sign("coarse")<0
print(json.dumps(dict(matched_antecedent=next(v for c,v in checks.items() if any(c)),
    times=[common[0],common[-1],len(common)],summary=summ,
    max_cross_step_peak_difference_Lps=coarse_fine,strict_reversals_between_grids=int(rev),runs=ledger),sort_keys=True,indent=2))
