import datetime as dt, json
from fractions import Fraction
from zoneinfo import ZoneInfo

x=json.load(open("CLOCKS.json"))
rows={}
for role,iso,_,_ in x["rows"]:
    at=dt.datetime.fromisoformat(iso)
    assert at.replace(tzinfo=ZoneInfo(x["local_zone"])).utcoffset()==at.utcoffset()
    rows[role]=at.astimezone(dt.timezone.utc)
lt=list(rows.values())
def diff(a,b): return int((rows[b]-rows[a]).total_seconds()//60)
summary={"utc":{k:t.strftime("%H:%M") for k,t in rows.items()},
    "gaps":[diff(*p) for p in [
        ("approx_ignition","warning_issue"),("hotspot_notification","warning_issue"),
        ("potentially_dangerous_notification","warning_issue"),("warning_decision","warning_issue")]],
    "nominal_nonretrospective_clock_counts":[sum(t.strftime("%H:%M")<=c for t in lt[1:]) for c in x["cutoffs_utc"]],
    "receipt_gate_counts":[0]*len(x["cutoffs_utc"]),
    "printed_row_mean_exact":str(Fraction(sum(x["table2_minutes"]),len(x["table2_minutes"])))}
assert x["independent_recipient_receipt"] is None
print(json.dumps(summary,sort_keys=True,indent=2))
