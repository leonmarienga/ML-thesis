"""Offline source-ledger arithmetic, never a telemetry or funding replay."""
from datetime import date
import json
from pathlib import Path

x = json.loads(Path(__file__).with_name("EVIDENCE.json").read_text())
values = [r["nominal_cfs"] for r in x["indirect_cfs"]]
row = x["indirect_cfs"][-1]
p = row["assigned_percent"]
v = row["nominal_cfs"]
lo, hi = v*(100-p)//100, v*(100+p)//100
def segment(a, b):
    return (date.fromisoformat(b)-date.fromisoformat(a)).days

def threshold(t):
    return {
        "nominal_at_or_above": sum(d >= t for d in values),
        "usgs_assigned_range": ("entirely_at_or_above" if lo >= t else
                                "entirely_below" if hi < t else "straddles")
    }

out = {
    "affected_calendar_dates_inclusive": 1+segment(x["gap_calendar_days_first"],x["gap_calendar_days_last"]),
    "rating_header_precedes_installation_calendar_days": segment(x["rating_header_start"],x["dated_installation"]),
    "retrospective_variants": len(values),
    "independent_episodes": 1,
    "reconstruction_spread_cfs": max(values)-min(values),
    "usgs_assigned_range_cfs": [lo,hi],
    "threshold_illustration": {str(t):threshold(t) for t in x["threshold_demo_cfs"]},
    "eligible_operational_peak_rows": int(x["original_peak_observed"] and x["operational_receipt_times_verified"])
}
print(json.dumps(out,indent=2, sort_keys=True))
