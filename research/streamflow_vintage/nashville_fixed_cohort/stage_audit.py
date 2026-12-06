"""Rebuild the fixed Nashville stage grid without imputation or warning-skill claims."""
from collections import Counter
import csv
from datetime import datetime as DT, timedelta
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sys
from plan import START, END, PAD_START, PAD_END, STEP

SERIES="050690da40c2403caba67006be8e4d6e"
FROZEN="f81aa302a91355e3e99e3bb8647e2cc500c18d9e"
LEVEL=Decimal("40.0")

def scan(root, status):
    src=json.loads(status.read_bytes())
    assert src["frozen_warning_commit"]==FROZEN
    with Path(__file__).with_name("REQUEST_PLAN.tsv").open() as stream:
        plan=[x for x in csv.DictReader(stream,delimiter="\t") if x["archive"]=="USGS"]
    assert len(src["partitions"])==len(plan)==14
    canonical={}
    counters=Counter()
    for i,(requested,receipt) in enumerate(zip(plan,src["partitions"]),1):
        assert receipt["name"]==f"stage-{i:02d}"
        assert (receipt["start"],receipt["end"])==(requested["start_utc"],requested["end_utc"])
        if receipt["status"]!="preserved":
            counters["uncertified_partitions"]+=1
            continue
        lo,hi=[DT.fromisoformat(receipt[x]) for x in ("start","end")]
        raw=(root/(receipt["name"]+".json")).read_bytes()
        assert sha256(raw).hexdigest()==receipt["sha256"]
        j=json.loads(raw)
        assert not any(l["rel"]=="next" for l in j["links"])
        assert len(j["features"])==j["numberReturned"]==receipt["returned"]<1000
        counters["certified_partitions"]+=1
        for feature in j["features"]:
            f=feature["properties"]
            assert (f["monitoring_location_id"],f["time_series_id"],f["parameter_code"],
                    f["statistic_id"],f["unit_of_measure"])==("USGS-03431500",SERIES,"00065","00011","ft")
            t=DT.fromisoformat(f["time"])
            assert t.utcoffset()==timedelta(0) and lo<=t<=hi
            value=Decimal(f["value"])
            assert value.is_finite()
            row=(value,f["approval_status"],f["qualifier"],f["last_modified"],f["method_category"])
            counters["raw_rows"]+=1
            if t in canonical:
                assert canonical[t]==row,(str(t),"conflicting shared record")
                assert t in (lo,hi),(str(t),"not a partition boundary")
                counters["exact_boundary_duplicates"]+=1
            else:
                canonical[t]=row
    return canonical,counters

def chunks(positions):
    result=[]
    for i in positions:
        if result and i==result[-1][-1]+1:
            result[-1].append(i)
        else:
            result.append([i])
    return result

def threshold_groups(values):
    runs=chunks(i for i,v in enumerate(values) if v is not None and v>=LEVEL)
    groups=[]
    for rr in runs:
        if not groups:
            groups=[rr[:]]
            continue
        gap=values[groups[-1][-1]+1:rr[0]]
        block=0
        decisive=False
        for v in gap:
            block=block+1 if v is not None and v<LEVEL else 0
            decisive=decisive or block>=96
        if decisive:
            groups.append(rr[:])
        else:
            groups[-1].extend(rr)
    return runs,groups

def main(captures, status, grid_path):
    observations,counters=scan(captures,status)
    grid=[PAD_START+i*STEP for i in range((PAD_END-PAD_START)//STEP+1)]
    assert len(grid)==4513
    membership=set(grid)
    assert set(observations)=={t for t in observations if PAD_START<=t<=PAD_END}
    accepted=[]
    with grid_path.open("x",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(["utc","index_window","value_ft","admission","last_modified"])
        for t in grid:
            obs=observations.get(t)
            in_index=START<=t<END
            if obs is None:
                status="missing"
            elif obs[1]!="Approved" or obs[2] is not None:
                status="qualified_or_unapproved"
            else:
                status="approved_exact"
            value=obs[0] if status=="approved_exact" else None
            accepted.append(value)
            counters["padded_"+status]+=1
            if in_index:
                counters["index_"+status]+=1
            w.writerow([t.isoformat(),int(in_index),str(value) if value is not None else "",status,obs[3] if obs is not None else ""])
    counters["off_grid_unique"]=len(set(observations)-membership)
    runs,groups=threshold_groups(accepted)
    cases=[]
    for g in groups:
        a,b=g[0],g[-1]
        if not START<=grid[a]<END:
            counters["clusters_without_index_onset"]+=1
            continue
        bounded=(a>0 and b+1<len(accepted) and accepted[a-1] is not None and accepted[b+1] is not None
                 and accepted[a-1]<LEVEL and accepted[b+1]<LEVEL and None not in accepted[a:b+1])
        cases.append({"first_at_or_above":grid[a].isoformat(),"last_at_or_above":grid[b].isoformat(),
            "at_or_above_slots":len(g),"fully_observed_boundaries":bounded,
            "entry_bracket":[grid[a-1].isoformat(),grid[a].isoformat()] if bounded else None,
            "exit_bracket":[grid[b].isoformat(),grid[b+1].isoformat()] if bounded else None})
    iv=[(t,v) for t,v in zip(grid,accepted) if START<=t<END and v is not None]
    assert len(iv)==counters["index_approved_exact"]
    assert not any(q["fully_observed_boundaries"] for q in cases) or iv
    maximum=max((v for _,v in iv),default=None)
    gaps=chunks(i for i,t in enumerate(grid) if START<=t<END and accepted[i] is None)
    print(json.dumps({"coverage":dict(counters),"index_slots":4320,"padded_slots":4513,
      "padded_raw_runs_at_or_above":len(runs),"threshold_ft":str(LEVEL),
      "index_at_or_above_samples":sum(v>=LEVEL for _,v in iv),
      "index_peak_ft":str(maximum) if maximum is not None else None,
      "index_peak_times":[t.isoformat() for t,v in iv if v==maximum],
      "index_unusable_runs":[[grid[p[0]].isoformat(),grid[p[-1]].isoformat(),len(p)] for p in gaps],
      "index_onset_clusters":cases,"public_receipt_verified":False},sort_keys=True,indent=2))
if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
