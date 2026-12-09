"""Replay documentary clock bounds, not a hydrological model score. Python 3 stdlib."""
import csv
import json
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

def parse(s):
    return datetime.fromisoformat(s).astimezone(timezone.utc) if s else None

def classify(lo, hi, threshold):
    if lo is not None and lo >= threshold:
        return "at_or_above"
    if hi is not None and hi < threshold:
        return "below"
    return "unresolved"

with Path(__file__).with_name("evidence.tsv").open() as f:
    records = list(csv.DictReader(f, delimiter="\t"))
assert all(None not in r and None not in r.values() for r in records)
rows = {r["id"]: r for r in records}
assert len(records) == len(rows) == 6
assert not any(r["release_clock"] or r["receipt_clock"] for r in records)
assert sum(r["clock_role"] == "gauge_assigned_impact_onset" for r in records) == 2
clocks = {k: parse(r["local_clock"]) for k, r in rows.items()}
cutoffs = list(map(parse, ["2022-07-28T10:31:00+00:00",
                          "2022-07-28T14:30:00+00:00",
                          "2022-07-29T13:36:00+00:00"]))
matrix = []
for t in cutoffs:
    matrix.append({
        "cutoff": t.isoformat(),
        "all_cited_clocks_before_cutoff": [k for k, v in clocks.items() if v and v <= t],
        "document_timestamps_before_cutoff": [k for k, v in clocks.items() if
                    rows[k]["clock_role"] == "document_timestamp" and v <= t],
        "verified_recipient_clock": [k for k, r in rows.items()
                    if r["receipt_clock"] and parse(r["receipt_clock"]) <= t],
    })
lower = Decimal("14.7") + Decimal("6")
# Documentary arithmetic only: no upper cap follows from a failing gauge.
# Illustrative non-agency threshold; compare against the later rounded narrative separately.
thresholds = {str(t): classify(lower, None, t) for t in
              map(Decimal, ["14.7", "20.7", "21.5", "22.1"])}
out = {
    "document_timestamp_separation_s": int((clocks["U2"] - clocks["U1"]).total_seconds()),
    "matrix": matrix,
    "conditional_documentary_lower_bound_ft": str(lower),
    "thresholds_with_no_upper_bound": thresholds,
    "later_report_central_value_above_teaching_threshold":
        Decimal(rows["K1"]["stage_ft"]) > Decimal("21.5"),
    "gauge_derived_impact_clocks": ["N2", "N3"],
}
assert [len(r["all_cited_clocks_before_cutoff"]) for r in matrix] == [2, 3, 5]
assert [len(r["document_timestamps_before_cutoff"]) for r in matrix] == [0, 1, 2]
assert not any(r["verified_recipient_clock"] for r in matrix)
assert thresholds == {"14.7": "at_or_above", "20.7": "at_or_above",
                      "21.5": "unresolved", "22.1": "unresolved"}
print(json.dumps(out, indent=2))
