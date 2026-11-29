"""Cross-check archived scores with a separate GDAL nearest-neighbor warp path."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean

from osgeo import gdal

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def main():
    p=ArgumentParser(description=__doc__)
    for k in ("scores","raw","footprint"):p.add_argument(k,type=Path)
    a=p.parse_args()
    gdal.UseExceptions()
    scored=json.loads(a.scores.read_text())
    dels=[]
    rows=[]
    for r in scored["cases"]:
        app=r["case_id"]
        if r["status"]!="complete":
            continue
        pts=[(int(t["x_5070"]),int(t["y_5070"])) for t in csv.DictReader((a.footprint/(app+".csv")).read_text().splitlines())]
        xx,yy=zip(*pts)
        x0,y0,x1,y1=min(xx)-1000,min(yy)-1000,max(xx)+1000,max(yy)+1000
        grids=[]
        for name in ("f24","f48","stage_end"):
            f=a.raw/app/(name+".grb2")
            require(sha256(f.read_bytes()).hexdigest()==r["sources"][name]["grib_sha256"],"Broken message receipt")
            t=gdal.Warp("",str(f),format="MEM",dstSRS="EPSG:5070",
                        outputBounds=(x0,y0,x1,y1),xRes=2000,yRes=2000,resampleAlg="near",dstNodata=-9999,
                        outputType=gdal.GDT_Float64,errorThreshold=0.0)
            grids.append(t.GetRasterBand(1).ReadAsArray())
        values=[]
        for x,y in pts:
            i,j=(x-x0)//2000,(y1-y)//2000
            ca,cb,ob=(float(grid[j,i]) for grid in grids)
            if ca>=0 and cb>=0 and ob>=0 and cb-ca>=-0.05:
                values.append((max(cb-ca,0),ca,ob))
        require(len(values)==r["common_valid_centers"],f"{app}: common mask mismatch")
        means=[fmean(x) for x in zip(*values)]
        err=max(abs(x-r[k]) for x,k in zip(means,("forecast_mm","persistence_mm","stage_iv_mm")))
        require(err<=1e-9, f"{app}: direct and warp means disagree by {err}")
        d=abs(means[0]-means[2])-abs(means[1]-means[2])
        require(abs(d-r["candidate_minus_persistence_absolute_error_mm"])<=1e-9, "Paired delta mismatch")
        dels.append(d)
        rows.append({"case_id":app,"checked_common_centers":len(values),"max_mean_discrepancy_mm":err})
    primary=scored["primary_aggregate"]
    if len(dels)<6:
        require(primary is None,"Small cohort aggregate was not suppressed")
    else:
        require(primary["n"]==len(dels) and abs(fmean(dels)-primary["mean_candidate_minus_persistence_absolute_error_mm"])<1e-9,
                "Aggregate differs")
    print(json.dumps({"method":"Independent GDAL exact nearest warp versus native containing cell mapping",
                      "checked_complete_cases":rows,"primary_aggregate_checked":primary is not None},sort_keys=True,indent=2))

if __name__=="__main__":
    main()
