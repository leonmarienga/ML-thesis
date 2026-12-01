"""Audit two historical planning editions; never substitute input issue for artifact availability."""
from datetime import datetime,timezone
import json
from pathlib import Path
from fractions import Fraction

DT=lambda t:datetime.fromisoformat(t).astimezone(timezone.utc)
ISO=lambda t:t.isoformat().replace("+00:00","Z")
CLOCKS=("clock_dc","clock_chicago","clock_la")

def run(d):
    rows=d["editions"]
    assert d["storm_id"]=="AL082021" and [x["advisory"] for x in rows]==[18,20]
    outputs=[]
    roles=[]
    for e in rows:
        for c in CLOCKS:
            assert e[c][-6:] == dict(clock_dc="-04:00",clock_chicago="-05:00",clock_la="-07:00")[c]
        clocks=[DT(e[c]) for c in CLOCKS]
        assert len(set(clocks))==1
        body=DT(e["updated_label_chicago_minute"])
        issue=DT(e["nhc_issue_utc"])
        assert issue < body and clocks[0].replace(second=0,microsecond=0)==body
        release=DT(e["first_available_utc"]) if e["first_available_utc"] else None
        if release is not None and release<body:
            raise ValueError("availability earlier than this edition's own dated content")
        roles.append((e["advisory"],issue,body,release))
        outputs.append(dict(advisory=e["advisory"],input_issue_utc=ISO(issue),
            body_update_minute_utc=ISO(body),cover_display_seconds_utc=ISO(clocks[0]),
            body_minus_input_minutes=int((body-issue).total_seconds()/60),first_available_utc=e["first_available_utc"]))
    cases=[]
    for t in d["teaching_cutoffs_utc"]:
        utc=DT(t)
        under_input=[a for a,i,_,_ in roles if i<=utc]
        under_body=[a for a,_,b,_ in roles if b<=utc]
        strict=[a for a,_,_,r in roles if r is not None and r<=utc]
        cases.append(dict(cutoff=t,latest_if_input_clock=max(under_input,default=None),
             latest_if_body_clock=max(under_body,default=None),latest_verified_release=max(strict,default=None)))
    changes={}
    for k in ("planning_counties","planning_population","planning_debris_cubic_yards","planning_estimated_roofs"):
        before,after=(x[k] for x in rows)
        changes[k]={"difference":after-before,"relative_change_exact":str(Fraction(after-before,before))}
    return {"edition_clocks":outputs,"planned_scope_changes":changes,
        "cutoff_examples_not_historical_decisions":cases,
        "input_only_clock_conflicts":sum(x["latest_if_input_clock"]!=x["latest_if_body_clock"] for x in cases),
        "verified_release_editions":sum(r[-1] is not None for r in roles)}

if __name__=="__main__":
    print(json.dumps(run(json.loads(Path(__file__).with_name("editions.json").read_text())),
                     sort_keys=True,indent=2))
