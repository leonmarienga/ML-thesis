"""Exact peak-reporting sensitivity using scale 1/10000 L/s at printed precision."""
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

folder, parent = map(Path, sys.argv[1:])
raw = parent.read_bytes()
assert sha256(raw).hexdigest()=="227d04855a254882889223e015621574497006aca526efb64e9756c3f0b8ff0f"
cases=json.loads(raw)["rows"]
series={}
comparisons={}
threshold=50*10000
steps=(5,15,30)
for case in cases:
    key=case["id"]
    report=(folder/(key+".rpt")).read_text(encoding="ascii")
    assert not re.search(r"\b(?:ERROR|WARNING)\s+\d+",report)
    assert report.count("<<< Subcatchment S1 >>>")==1
    body=report.split("<<< Subcatchment S1 >>>")[1].split("<<<")[0]
    rows=[line.split() for line in body.splitlines() if line.lstrip().startswith("01/03/2000")]
    support=[(f"{i//60:02d}:{i%60:02d}:00") for i in range(241)]
    assert len({r[1] for r in rows})==len(rows) and all(len(r)==5 for r in rows)
    assert [r[1] for r in rows][:240]==support[:240] and [r[1] for r in rows] in (support,support[:240])
    assert all(re.fullmatch(r"\d+\.\d{4}",r[4]) for r in rows)
    q=[int(Decimal(r[4])*10000) for r in rows[:240]]
    ref=max(q)
    assert Decimal(str(case["peak_lps"]))*10000==ref
    series[key]=sha256(",".join(map(str,q)).encode()).hexdigest()
    comparisons[key]=dict(reference=ref,probe=case["probe"],grid=case["grid"],cadence={})
    for d in steps:
        points=[max(q[p::d]) for p in range(d)]
        blocks=[sum(q[i:i+d]) for i in range(0,240,d)]
        assert all(p<=ref for p in points) and max(blocks)<=ref*d
        comparisons[key]["cadence"][d]=dict(point_peaks=points,peak_block_sum=max(blocks))
summary=[]
for grid in ("fine","coarse"):
    scope=[r for r in comparisons.values() if r["grid"]==grid and r["probe"]]
    assert len(scope)==12
    for d in steps:
        point_summary=[(key,ph,r["reference"]-p) for key,r in comparisons.items()
                       if r["grid"]==grid and r["probe"] for ph,p in enumerate(r["cadence"][d]["point_peaks"])]
        max_loss=max(loss for _,_,loss in point_summary)
        block_loss=max(Fraction(r["reference"],10000)-Fraction(r["cadence"][d]["peak_block_sum"],10000*d) for r in scope)
        misses=sum(p<threshold<=r["reference"] for r in scope for p in r["cadence"][d]["point_peaks"])
        block_misses=sum(r["cadence"][d]["peak_block_sum"]<threshold*d<=r["reference"]*d for r in scope)
        a=comparisons["horton_day1_six_hours_probe_"+grid]
        b=comparisons["horton_day7_six_hours_probe_"+grid]
        contrast=[y-x for x,y in zip(a["cadence"][d]["point_peaks"],b["cadence"][d]["point_peaks"],strict=True)]
        summary.append(dict(grid=grid,cadence=d,point_cases=len(point_summary),max_point_loss=max_loss,
            worst_case_count=sum(loss==max_loss for _,_,loss in point_summary),
            point_below_50=misses,block_below_50=block_misses,max_block_loss_lps=str(block_loss),
            contrast_min=min(contrast),contrast_max=max(contrast),contrast_zero=sum(x==0 for x in contrast),
            contrast_negative=sum(x<0 for x in contrast)))
print(json.dumps(dict(scale=10000,series_sha256=series,cases=comparisons,summary=summary),sort_keys=True,separators=(",",":")))
