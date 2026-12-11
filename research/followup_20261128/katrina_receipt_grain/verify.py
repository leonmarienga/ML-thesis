"""Recheck the evidence-grain boundary, not shipment or accounting records."""
import csv
from pathlib import Path

rows = list(csv.DictReader(Path(__file__).with_name("observations.csv").open()))
by = {r["key"]: r for r in rows}
assert len(rows) == len(by) == 9

def may_infer_yield(dispatch, receipt):
    return (
        dispatch["stage"] == "dispatch"
        and receipt["stage"] == "distribution_site_receipt"
        and receipt["precision"] == "verified_matched"
        and dispatch["cohort"] == receipt["cohort"]
        and dispatch["unit"] == receipt["unit"]
        and receipt["value"] != ""
        and dispatch["value"] != ""
        and 0 <= int(receipt["value"]) <= int(dispatch["value"])
        and int(dispatch["value"]) > 0
    )

observed_dispatch = by["domestic_forward"]
assert observed_dispatch["value"] == "220000"
assert by["destination_receipt"]["value"] == ""
assert not may_infer_yield(observed_dispatch, by["destination_receipt"])
for k in ("domestic_recall", "domestic_ineligible", "foreign_forward", "foreign_plan",
          "remaining_description", "warehouse_paid", "warehouse_pending"):
    assert not may_infer_yield(observed_dispatch, by[k]), k
# Fictional controls: verified zero is distinct from blank; contradictory observations fail.
control = dict(observed_dispatch, stage="distribution_site_receipt", precision="verified_matched", value="0")
assert may_infer_yield(observed_dispatch, control)
assert not may_infer_yield(observed_dispatch, dict(control, value="220001"))
assert not may_infer_yield(observed_dispatch, dict(control, cohort="another_shipment"))
assert not may_infer_yield(observed_dispatch, dict(control, unit="pallet"))
# This is a diagnostic sum of reported mentions, NOT a stock reconciliation.
reported_sum = sum(int(by[k]["value"]) for k in
                   ("foreign_forward", "foreign_plan", "remaining_description"))
assert reported_sum == 101
assert by["foreign_plan"]["precision"] == "planned"
assert by["warehouse_pending"]["precision"] == "pending"
print("9 typed source statements; 8 historical receipt substitutions refused")
print("4 fictional receipt controls; reported percentage mentions 101 (not a mass balance)")
print("Admitted historical yields: 0; funding labels: 0")
