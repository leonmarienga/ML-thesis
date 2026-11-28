"""Compute predeclared IMSR date-only retrospective benchmark; no live sources."""
import csv
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import statistics
import sys

INPUT_SHA = "6049111a62c3dfd104cf176dab41a58a3cefe0ad7dbd6906b3a032fceb1b7671"
GACCS = "AICC EACC GBCC NRCC NWCC ONCC OSCC RMCC SACC SWCC".split()
SEASONS = (2020, 2021)
DAY = dt.timedelta(days=1)

def load(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != INPUT_SHA:
        raise ValueError("Not the pinned IMSR version")
    rows = {}
    with path.open(newline="", encoding="utf-8-sig") as f:
        for record in csv.DictReader(f):
            d = dt.date.fromisoformat(record["imsr_date"])
            key = d, record["gacc"]
            if key in rows:
                raise ValueError(f"Duplicate source key: {key}")
            val = record["personnel"]
            rows[key] = int(val) if re.fullmatch(r"[0-9]+", val) else None
    return rows

def evaluate(rows):
    keys = []
    for yr in SEASONS:
        d = dt.date(yr, 8, 1)
        while d <= dt.date(yr, 10, 31):
            for region in GACCS:
                inputs = {"t_minus_2":d-2*DAY, "t_minus_1":d-DAY, "t":d}
                missing = [s for s,t in inputs.items() if (t,region) not in rows]
                invalid = [s for s,t in inputs.items() if (t,region) in rows and rows[(t,region)] is None]
                rec = {"target_date":d.isoformat(),"gacc":region,"missing":";".join(missing),
                       "invalid":";".join(invalid),"p0_abs_error":"","p1_abs_error":""}
                if not missing and not invalid:
                    a,b,y = [rows[(t,region)] for t in inputs.values()]
                    rec["p0_abs_error"]=abs(y-b)
                    rec["p1_abs_error"]=abs(y-max(0,(3*b-a)/2))
                keys.append(rec)
            d+=DAY
    groups=[]
    for yr in SEASONS:
        for region in GACCS:
            matched=[r for r in keys if int(r["target_date"][:4])==yr and r["gacc"]==region]
            groups.append({"season":yr,"gacc":region,"n_planned":len(matched),**summarize(matched)})
    season=[]
    for yr in SEASONS:
        gr=[r for r in groups if r["season"]==yr and r["n_scored"]]
        if not gr:
            raise ValueError("No eligible region in season")
        p0=statistics.mean(r["p0_mae"] for r in gr)
        p1=statistics.mean(r["p1_mae"] for r in gr)
        season.append({"season":yr,"n_gacc":len(gr),"n_scored":sum(r["n_scored"] for r in gr),
                       "p0_mae_equal_gacc":p0,"p1_mae_equal_gacc":p1,"delta":p1-p0,
                       "fractional_improvement":(p0-p1)/p0 if p0 else None})
    overall={"by_season":season,"n_planned":len(keys),"pooled_row":summarize(keys),
             "equal_season_delta":statistics.mean(x["delta"] for x in season),
             "passes_advance":all(x["fractional_improvement"] is not None and x["fractional_improvement"]>=0.05 for x in season)}
    return keys,groups,overall

def summarize(rows):
    ok=[r for r in rows if r["p0_abs_error"]!=""]
    return {"n_scored":len(ok),
            **{f"p{k}_mae":statistics.mean(r[f"p{k}_abs_error"] for r in ok) if ok else None for k in (0,1)}}

def main():
    source, out = map(Path, sys.argv[1:])
    out.mkdir(exist_ok=True)
    keys, groups, overall = evaluate(load(source))
    for name, rows in [("case-errors.csv",keys),("season-gacc.csv",groups)]:
        with (out/name).open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    (out/"result.json").write_text(json.dumps(overall,sort_keys=True,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
