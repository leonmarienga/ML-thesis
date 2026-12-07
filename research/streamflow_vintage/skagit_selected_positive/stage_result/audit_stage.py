"""Skagit stage audit; exact thresholds, no interpolation or warning score."""
from collections import Counter
from datetime import datetime as DT, timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import csv
import json
import re
import sys
START=DT.fromisoformat("2021-11-13T00:00:00Z")
END=DT.fromisoformat("2021-11-19T00:00:00Z")
PAD_START=START-timedelta(days=2)
PAD_END=END+timedelta(days=2)
GRID=timedelta(minutes=30)

FROZEN = "328e85330dd20b8a656c29e3e327759bdd0f678f"
LEVEL = Decimal("28.0")
NATIVE_FIELDS=("monitoring_location_id","parameter_code","statistic_id","unit_of_measure")
EXPECTED=("USGS-12200500","00065","00011","ft")


def scan(root, status, plan_file, warn_file):
    receipt=json.loads(status.read_bytes())
    assert receipt["frozen_warning_commit"]==FROZEN
    assert sha256(warn_file.read_bytes()).hexdigest()==receipt["warning_receipt_sha256"]
    with plan_file.open() as f:
        plan=[r for r in csv.DictReader(f,delimiter="\t") if r["archive"]=="USGS"]
    assert len(plan) == len(receipt["partitions"])==10
    seen={}
    counts=Counter()
    identifiers=set()
    for i,(wanted,row) in enumerate(zip(plan,receipt["partitions"]),1):
        name=f"stage-{i:02d}"
        assert (row["name"],row["start"],row["end"])==(name,wanted["start_utc"],wanted["end_utc"])
        if row["status"]!="preserved":
            counts["uncertified_partitions"]+=1
            continue
        u=urlsplit(row["url"])
        assert (u.scheme,u.netloc,u.path)==("https","api.waterdata.usgs.gov","/ogcapi/v1/collections/continuous/items")
        assert parse_qs(u.query)=={"monitoring_location_id":[EXPECTED[0]],"parameter_code":[EXPECTED[1]],
            "datetime":[row["start"]+"/"+row["end"]],"limit":["1000"],"f":["json"]}
        raw=(root/(name+".json")).read_bytes()
        headers=(root/(name+".headers")).read_bytes()
        assert sha256(raw).hexdigest()==row["sha256"]
        assert sha256(headers).hexdigest()==row["headers_sha256"]
        assert row["http_status"]==200 and row["curl_exit"]==0
        assert (root/(name+".url")).read_text().strip()==row["url"]
        assert re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",headers)[-1]==b"200"
        doc=json.loads(raw)
        assert len(doc["features"])==doc["numberReturned"]==row["returned"]<1000
        assert all(link["rel"]!="next" for link in doc["links"])
        counts["certified_partitions"]+=1
        lo,hi=map(DT.fromisoformat,(row["start"],row["end"]))
        for feature in doc["features"]:
            data=feature["properties"]
            assert tuple(data[x] for x in NATIVE_FIELDS)==EXPECTED
            identifiers.add(data["time_series_id"])
            assert len(identifiers)==1,"mixed time-series metadata"
            t=DT.fromisoformat(data["time"])
            assert t.utcoffset()==timedelta(0) and lo<=t<=hi
            v=Decimal(data["value"])
            assert v.is_finite()
            props=(v,data["approval_status"],data["qualifier"],data["last_modified"],data["method_category"])
            counts["raw_rows"]+=1
            if t in seen:
                assert seen[t]==props and t in (lo,hi),("duplicate conflict",t)
                counts["exact_duplicate_boundary_rows"]+=1
            else:
                seen[t]=props
    return seen, counts, sorted(identifiers)


def accepted(row):
    return row is not None and row[1]=="Approved" and row[2] is None


def contiguous(indices):
    groups=[]
    for i in indices:
        if groups and groups[-1][-1]+1==i:
            groups[-1].append(i)
        else:
            groups.append([i])
    return groups


def ranges(grid, groups):
    return [[grid[g[0]].isoformat(),grid[g[-1]].isoformat(),len(g)] for g in groups]


def report(root, status, plan_file, warn_file, grid_out, offgrid_out):
    records,counts,ids=scan(root,status,plan_file,warn_file)
    assert counts["certified_partitions"]==10, "no numerical audit on incomplete capture"
    grid=[PAD_START + i*GRID for i in range((PAD_END-PAD_START)//GRID+1)]
    mask=set(grid)
    in_scope=lambda t:START<=t<END
    assert len(grid)==481 and sum(in_scope(t) for t in grid)==288
    gvalues=[]
    with grid_out.open("x",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(("utc","scope","value_ft","status"))
        for t in grid:
            a=records.get(t)
            v=a[0] if accepted(a) else None
            gvalues.append(v)
            w.writerow((t.isoformat(),"index" if in_scope(t) else "pad","" if v is None else str(v),
                        "accepted" if v is not None else "excluded" if a else "missing"))
    off=[(t,a[0]) for t,a in sorted(records.items()) if t not in mask and accepted(a)]
    with offgrid_out.open("x",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(("utc","scope","value_ft"))
        for t,v in off:
            w.writerow((t.isoformat(),"index" if in_scope(t) else "pad",str(v)))
    g_index=[(t,v) for t,v in zip(grid,gvalues) if in_scope(t) and v is not None]
    off_index=[(t,v) for t,v in off if in_scope(t)]
    missing=contiguous(i for i,t in enumerate(grid) if in_scope(t) and gvalues[i] is None)
    above=contiguous(i for i,v in enumerate(gvalues) if v is not None and v>=LEVEL)
    runs=[]
    for r in above:
        if not any(in_scope(grid[i]) for i in r):
            continue
        i,j=r[0],r[-1]
        entry=[grid[i-1].isoformat(),grid[i].isoformat()] if i>0 and gvalues[i-1] is not None and gvalues[i-1]<LEVEL else None
        exit=[grid[j].isoformat(),grid[j+1].isoformat()] if j+1<len(grid) and gvalues[j+1] is not None and gvalues[j+1]<LEVEL else None
        runs.append({"samples":len(r),"first":grid[i].isoformat(),"last":grid[j].isoformat(),
                     "entry_bracket":entry,"exit_bracket":exit,"touches_padding":not(in_scope(grid[i]) and in_scope(grid[j]))})
    def describe(points):
        m=max((v for _,v in points),default=None)
        return {"approved_samples":len(points),"at_or_above":sum(v>=LEVEL for _,v in points),
                "peak_ft":str(m) if m is not None else None,"peak_times":[t.isoformat() for t,v in points if v==m]}
    native=sorted((t,a[0]) for t,a in records.items() if accepted(a))
    native_gaps=Counter(int((b[0]-a[0]).total_seconds()) for a,b in zip(native,native[1:]))
    native_up=[]
    native_down=[]
    for (s,a),(t,b) in zip(native,native[1:]):
        if t-s<=GRID:
            if in_scope(t) and a<LEVEL<=b:
                native_up.append([s.isoformat(),str(a),t.isoformat(),str(b)])
            elif in_scope(s) and a>=LEVEL>b:
                native_down.append([s.isoformat(),str(a),t.isoformat(),str(b)])
    native_left_censored=[]
    for i,(t,v) in enumerate(native):
        if in_scope(t) and v>=LEVEL and (i==0 or t-native[i-1][0]>GRID):
            native_left_censored.append(t.isoformat())
    excluded=[{"utc":t.isoformat(),"approval_status":a[1],"qualifier":a[2]}
              for t,a in sorted(records.items()) if not accepted(a)]
    native_long_gaps=[[a[0].isoformat(),b[0].isoformat(),int((b[0]-a[0]).total_seconds())]
                      for a,b in zip(native,native[1:]) if b[0]-a[0]>GRID]
    return {"input_coverage":dict(counts),"excluded_records":excluded,"native_long_gaps":native_long_gaps,
            "index_native":describe([(t,v) for t,v in native if in_scope(t)]),
            "native_spacing_seconds":dict(sorted(native_gaps.items())),
            "index_native_rise_brackets":native_up,"index_native_fall_brackets":native_down,
            "index_native_left_censored_after_gap":native_left_censored,"series":ids,"index_30m":describe(g_index),"index_off_grid":describe(off_index),
            "padded_30m":describe([(t,v) for t,v in zip(grid,gvalues) if v is not None]),
            "padded_off_grid":describe(off),"index_30m_gap_runs":ranges(grid,missing),
            "index_30m_sampled_runs":runs,"analytic_stage_ft":str(LEVEL),"public_receipt_established":False,
            "warning_skill_estimated":False,"original_stage_datum_confirmed_by_this_audit":False}


if __name__=="__main__":
    print(json.dumps(report(*map(Path,sys.argv[1:])),indent=2,sort_keys=True))

