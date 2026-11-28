import csv
from collections import defaultdict,Counter
from hashlib import sha256
from io import TextIOWrapper
import json,math,statistics as st,sys
from pathlib import Path
from zipfile import ZipFile

SPEC={
 2023:("tdw2p.bytes","fb3418a7bda42df7c208310ab75eb3c34da1322190934afbf728889fe287941a"),
 2024:("wmuhs.bytes","99cdecc243640a24da4ae996e77a367662e9dcdb15001114e3f4396a94f7e8d0"),
}

def load(folder,y):
    filename,digest=SPEC[y]
    p=folder/filename
    if sha256(p.read_bytes()).hexdigest()!=digest: raise ValueError("source hash mismatch")
    out=defaultdict(dict)
    dup=set();counts=Counter()
    with ZipFile(p) as z:
        member=f"Firegrowth_groups_v1_1_{y}.csv"
        if z.namelist()!=[member] or z.getinfo(member).file_size>80000000:
            raise ValueError("archive layout mismatch")
        with z.open(member) as stream:
            for row in csv.DictReader(TextIOWrapper(stream,encoding="utf-8-sig",newline="")):
                counts["source_rows"]+=1
                fid=row["ID"].strip()
                if not fid or int(row["year"])!=y:raise ValueError("event source key mismatch")
                dob=int(row["DOB"])
                if dob in out[fid]:dup.add(fid)
                try:
                    k=int(row["fireday"]); area=float(row["cumuarea"]); g=float(row["firearea"])
                    valid=0<dob<=365+(y%4==0) and k>=1 and math.isfinite(area) and math.isfinite(g) and area>0 and g>=0
                except ValueError: valid=False
                out[fid][dob]=(k,area,g) if valid else None
    return out,dup,counts

def predictions(a,b):
    r=math.sqrt(b);step=r-math.sqrt(a)
    return b-a,(r+step)**2-b

def run(folder,out):
    all_data={y:load(folder,y) for y in SPEC}
    shared=set.intersection(*(set(x[0]) for x in all_data.values()))
    metrics=[]
    cases=[]
    for y,(events,dup,c) in all_data.items():
        c.update({"source_fire_ids":len(events),"shared_id_excluded":len(shared),"duplicate_fire_ids":len(dup)})
        for fid in sorted(events):
            if fid in shared or fid in dup:continue
            d=events[fid]
            for t in sorted(d):
                if any(j not in d for j in (t-2,t-1,t)):
                    c["missing_date_triplet"]+=1;continue
                triple=[d[j] for j in (t-2,t-1,t)]
                if any(v is None for v in triple):
                    c["invalid_area_or_day"]+=1;continue
                ((k,a,_),(m,b,g1),(n,v,g2))=triple
                if (m,n)!=(k+1,k+2):
                    c["inconsistent_fireday"]+=1;continue
                if b<a or v<b or abs((b-a)-g1)>0.01 or abs((v-b)-g2)>0.01:
                    c["unreconciled_archive_areas"]+=1;continue
                p0,p1=predictions(a,b)
                cases.append({"year":y,"fire_id":fid,"dob":t,"t_minus_2_area":a,"t_minus_1_area":b,"target_mapped_growth":g2,
                              "persistence":p0,"radial":p1,"persistence_abs_error":abs(g2-p0),"radial_abs_error":abs(g2-p1)})
        yr=[r for r in cases if r["year"]==y]
        groups=defaultdict(list)
        for r in yr:groups[r["fire_id"]].append(r)
        if not groups:raise ValueError("unadjudicated: no matched fires")
        def risk(key):return st.mean(st.mean(r[key] for r in a) for a in groups.values())
        a,b=risk("persistence_abs_error"),risk("radial_abs_error")
        metrics.append({"year":y,"scored_fires":len(groups),"scored_days":len(yr),
                        "audit":dict(c),"equal_fire_mae_persistence_ha":a,"equal_fire_mae_radial_ha":b,
                        "reduction":(a-b)/a if a>0 else None,
                        "pooled_mae_persistence_ha":st.mean(r["persistence_abs_error"] for r in yr),
                        "pooled_mae_radial_ha":st.mean(r["radial_abs_error"] for r in yr),
                        "day_better":sum(r["radial_abs_error"]<r["persistence_abs_error"]-1e-9 for r in yr),
                        "day_worse":sum(r["radial_abs_error"]>r["persistence_abs_error"]+1e-9 for r in yr),
                        "explicit_zero_targets":sum(r["target_mapped_growth"]==0 for r in yr)})
    out.mkdir(exist_ok=False)
    with (out/"case-errors.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(cases[0]),lineterminator="\n");w.writeheader();w.writerows(cases)
    (out/"result.json").write_text(json.dumps({"by_year":metrics,
                     "passed":all(m["reduction"] is not None and m["reduction"]>=0.05 for m in metrics)},
                      sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
