import datetime
import json
from pathlib import Path

rows = json.loads(Path(__file__).with_name("evidence.json").read_text())["records"]
original, new = rows["original"], rows["replacement"]
assert new["supersedes"] == original["id"]
a, b, c, d = map(datetime.date.fromisoformat, [original["action_date"],
    new["performance_start"], new["performance_end"], new["action_date"]])
assert a < b <= c < d
claims = rows["reimbursement"]
assert claims["questioned_ineligible_usd"] + claims["questioned_unsupported_usd"] == claims["audit_total_usd"]
dfa = rows["ny_dfa_values"]
assert round(dfa["source_signature_value_usd"] / 1e6) * 1e6 == dfa["source_aggregate_value_usd"]
assert rows["closeout"]["amount_usd"] is None and rows["closeout"]["posting_date"] is None
assert rows["ny_ma_snapshot"]["signed_task_rows"] is None
assert rows["late_state_approvals"]["id_list_public_in_report"] is False
output = {
    "replacement_action_days_after_original_issue": (d-a).days,
    "replacement_action_days_after_performance_start": (d-b).days,
    "replacement_action_days_after_performance_end": (d-c).days,
    "replacement_performance_dates_inclusive": (c-b).days+1,
    "misdated_replacement_if_performance_used_as_action_days": sum(
        b <= a+datetime.timedelta(days=i) < d for i in range((d-a).days+1)),
    "nominal_scope_difference_usd_not_ledger_transaction": new["instrument_notional_usd"]-original["instrument_notional_usd"],
    "questioned_cost_sum_usd_not_ledger_transaction": claims["audit_total_usd"],
    "dfa_rounding_compatible_not_roster_proof": True,
    "state_signature_subset_linked_to_dla_ids": False,
    "eligible_signed_declaration_labels": 0,
}
print(json.dumps(output, indent=2))
