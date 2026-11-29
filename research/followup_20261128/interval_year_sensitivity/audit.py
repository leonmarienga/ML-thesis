"""No training: compare fixed interval coverages after removal of one FY block."""
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
import csv, hashlib, io, sys

FILES={
 "cqr_case_intervals.csv":"a58ca45e4e2aac067c7e70b1aa87501d57be4980791bf66a1eed5b9e718ad28d",
 "forward_prediction_intervals.csv":"dff977a755417ee88fe45bcca71488d1930733d8085d1c760b136a81b616771e",
}
YEARS=tuple(range(2020,2025))
LEVELS=("0.8","0.9")
def group(path, name, method):
    b=(path/name).read_bytes()
    if hashlib.sha256(b).hexdigest()!=FILES[name]:
        raise ValueError(f"Unpinned interval input: {name}")
    out={}
    for r in csv.DictReader(io.StringIO(b.decode())):
        if method=="residual" and not (r["variant"]=="nested_metadata" and r["method"]=="dollar"):
            continue
        year=int(r["fyDeclared"])
        if year not in YEARS or r["level"] not in LEVELS:
            raise ValueError("Year or interval level outside frozen scope")
        key=(year,int(r["disasterNumber"]),r["level"])
        if key in out:
            raise ValueError("Duplicate interval")
        if method=="residual":
            assert int(r["last_calibration_year"])<year
            y,l,h=(D(r[c]) for c in ("target","lower_usd","upper_usd"))
        else:
            y,l,h=(D(r[c]) for c in ("actual","lower","upper"))
        assert y>=0 and 0<=l<=h
        covered=l<=y<=h
        assert covered==(r["covered"] in ("1","True"))
        out[key]=(y,l,h,covered)
    assert len(out)==616
    return out

def report(a,b, output):
    assert a.keys()==b.keys() and len({i for _,i,_ in a})==308
    for key,value in a.items():
        assert abs(value[0]-b[key][0])<D(".01")
        assert (value[0]>=50000000)==(b[key][0]>=50000000)
    nests=[]
    for name,method in (("cqr",a),("residual",b)):
        counts=Counter()
        for y,i,lev in method:
            if lev != "0.8":
                continue
            v,w=method[y,i,"0.8"],method[y,i,"0.9"]
            assert v[0]==w[0]
            counts["n"]+=1
            counts["lower_endpoint_above_80_by_gt_cent"]+=w[1]-v[1]>D(".01")
            counts["upper_endpoint_below_80_by_gt_cent"]+=v[2]-w[2]>D(".01")
            counts["lost_coverage"]+=v[3] and not w[3]
        assert counts["n"]==308
        nests.append({"method":name,**counts})
    output.mkdir()
    dump(output/"nesting.csv",nests)
    rows=[]
    for lev in LEVELS:
        for scope in ("all","50m_plus"):
            unit={k for k in a if k[2]==lev and (scope=="all" or a[k][0]>=50000000)}
            assert len(unit)==(308 if scope=="all" else 9)
            cells=[("full","none",unit)]
            for y in YEARS:
                cells.append(("year_only",y,{k for k in unit if k[0]==y}))
                cells.append(("omit_one_year",y,{k for k in unit if k[0]!=y}))
            for mode,year,keys in cells:
                assert keys
                c=Counter((a[k][3],b[k][3]) for k in keys)
                delta=(c[True,False]-c[False,True])/len(keys)*100
                rows.append({"nominal":lev,"scope":scope,"view":mode,"year":year,"n":len(keys),
                    "both_cover":c[True,True],"cqr_only":c[True,False],"residual_only":c[False,True],"neither":c[False,False],
                    "cqr_covered":c[True,True]+c[True,False],"residual_covered":c[True,True]+c[False,True],
                    "cqr_minus_residual_coverage_pp":f"{delta:.6f}"})
    dump(output/"paired_by_year.csv",rows)

def dump(path, rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader(); w.writerows(rows)

if __name__=="__main__":
    source,out=map(Path,sys.argv[1:])
    report(group(source,"cqr_case_intervals.csv","cqr"),group(source,"forward_prediction_intervals.csv","residual"),out)
