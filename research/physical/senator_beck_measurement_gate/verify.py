"""Replay metadata calendar bounds and fictional rating arithmetic only."""
from datetime import date, datetime, timedelta, timezone
import itertools
import json
from pathlib import Path

p = Path(__file__).resolve().parent
f = json.loads((p / "inputs.json").read_text())
rows = []
for y, a, b in f["paper_calendar_envelopes"]:
    end = date.fromisoformat(f"{y}-{b}")
    start = date.fromisoformat(f"{y}-{a}")
    year_days = (date(y+1,1,1) - date(y,1,1)).days
    span = (end-start).days+1
    rows.append({"year":y,"calendar_days":year_days,"inclusive_span_days":span,"outside_span_days":year_days-span})
def utc_end(y,doy,hhmm):
    start=datetime(y,1,1,tzinfo=timezone(timedelta(hours=-7)))
    if not 1<=doy<=(date(y+1,1,1)-date(y,1,1)).days or hhmm not in range(100,2401,100):
        raise ValueError("invalid archive end key")
    return (start+timedelta(days=doy-1,hours=hhmm//100)).astimezone(timezone.utc).isoformat()
ends=[utc_end(*s) for s in [(2012,60,2400),(2012,61,100),(2012,366,2400),(2011,180,100)]]
for a in [(2012,0,100),(2011,366,100),(2012,60,0),(2012,60,1260)]:
    try:
        utc_end(*a)
    except ValueError:
        continue
    raise AssertionError(a)
k,o,power=f["metadata_curve"]
q=lambda h:k*(h+o)**power
pairs=[((q(a)+q(b))/2,q((a+b)/2)) for a,b in itertools.combinations(f["fictional_stages_ft"],2)]
assert all(a>b for a,b in pairs)
out={"season_rows":rows,"outside_total":sum(r["outside_span_days"] for r in rows),
     "clock_examples":ends,"synthetic_pairs":len(pairs),
     "max_order_gap_cfs":round(max(a-b for a,b in pairs),9),
     "threshold_disagreements":sum(a>=f["fictional_threshold_cfs"]>b for a,b in pairs),
     "relative_log_step":round(1-f["metadata_step"][1]/f["metadata_step"][0],9)}
print(json.dumps(out,indent=2))
