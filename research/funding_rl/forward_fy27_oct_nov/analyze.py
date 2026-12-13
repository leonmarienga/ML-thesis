"""Verify the fixed, label-free FY2027 metadata capture without searching outcomes."""
from collections import defaultdict
import csv
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys

root=Path(sys.argv[1])
for line in (root/"INPUTS.sha256").read_text().splitlines():
    digest,name=line.split()
    assert sha256((root/name).read_bytes()).hexdigest()==digest
fields="disasterNumber femaDeclarationString state fyDeclared declarationType declarationDate incidentType declarationTitle incidentBeginDate incidentEndDate".split()
timefields={"declarationDate","incidentBeginDate","incidentEndDate"}

def timestamp(x):
    if x is None:
        return None
    if isinstance(x,int):
        return datetime(1970,1,1,tzinfo=timezone.utc)+timedelta(milliseconds=x)
    t=datetime.fromisoformat(x)
    assert t.utcoffset()==timedelta(0)
    return t

def collapse(rows,mirror=False):
    g=defaultdict(list)
    for r in rows:
        assert set(r)==set(fields)
        assert r["fyDeclared"]==2027 and r["declarationType"]=="DR"
        key=r["femaDeclarationString"]
        assert key==f'DR-{r["disasterNumber"]}-{r["state"]}'
        target={k:timestamp(v) if k in timefields else v for k,v in r.items()}
        ds,begin,end=[target[k] for k in ("declarationDate","incidentBeginDate","incidentEndDate")]
        assert date(2026,10,1)<=ds.date()<date(2026,12,1) and begin<=ds and (end is None or end>=begin)
        assert not g[key] or g[key][0]==target
        g[key].append(target)
    return g

db=json.loads((root/"openfema.json").read_bytes())
of=db["DisasterDeclarationsSummaries"]
meta=db["metadata"]
assert meta["filter"]=="fyDeclared eq 2027 and declarationType eq 'DR' and declarationDate ge 2026-10-01T00:00:00Z and declarationDate lt 2026-12-01T00:00:00Z"
assert meta["skip"]==0 and set(meta["select"].split(", "))==set(fields)
assert len(of)==meta["count"]<meta["top"]==1000
gis=json.loads((root/"gis.json").read_bytes())
assert "error" not in gis and not gis.get("exceededTransferLimit",False)
o=collapse(of)
g=collapse([v["attributes"] for v in gis["features"]],mirror=True)
common=sorted(set(o)&set(g))
conflicts={k:[f for f in fields if o[k][0][f]!=g[k][0][f]] for k in common}
conflicts={k:v for k,v in conflicts.items() if v}
prior=list(csv.DictReader((root/"PINNED_PRIOR.tsv").open(),delimiter="\t"))
assert len(prior)==len({a["declaration"] for a in prior})==17
roster=[]
overlap=[]
for key, rows in sorted(o.items()):
    r=rows[0]
    dd,b,e=[r[k].date() if r[k] else None for k in ("declarationDate","incidentBeginDate","incidentEndDate")]
    if e:
        for a in prior:
            if a["incident_end_utc_date"] and max(date.fromisoformat(a["incident_begin_utc_date"]),b)<=min(date.fromisoformat(a["incident_end_utc_date"]),e):
                overlap.append([a["declaration"],key])
    roster.append(dict(declaration=key,declared=str(dd),incident_begin=str(b),incident_end=str(e) if e else None,
        title=r["declarationTitle"],hazard=r["incidentType"],openfema_area_rows=len(rows),outcomes="UNOPENED",review_clock="UNVERIFIED",
        first_later_maturity_day=str(dd.replace(year=dd.year+3)+timedelta(days=91)),
        mirror_status="MISSING" if key not in g else "CONFLICT" if key in conflicts else "AGREE",
        episode_status="CONSERVATIVE_BAVI_LINK_TO_DR-4931-MP" if key=="DR-4946-GU" else "UNADJUDICATED"))
assert not set(o)&{a["declaration"] for a in prior}
assert ["DR-4931-MP","DR-4946-GU"] in overlap
out=dict(rows_openfema=len(of),distinct_openfema=len(o),distinct_mirror=len(g),strict_source_agreement=bool(o) and set(o)==set(g) and not conflicts,
    mirror_missing=sorted(set(o)-set(g)),mirror_only=sorted(set(g)-set(o)),conflicts=conflicts,
    case_interval_triage_pairs=overlap,firm_episode_pair=["DR-4931-MP","DR-4946-GU"],
    disposition="DISCOVERY_ONLY",roster=roster,openfema_response_utc=meta["rundate"])
print(json.dumps(out,sort_keys=True,indent=2))
