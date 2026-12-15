"""Check source arithmetic and assert no promotion across incompatible accounting scopes."""
from datetime import datetime, date, timezone
from pathlib import Path
from copy import deepcopy
import json
import sys

def require(condition, name):
    if not condition:
        raise ValueError(name)

def assess(d):
    require(d["disaster"] == "4673-DR-FL" and d["report_number"] == 22 and d["ma_page"] == 28, "source scope")
    m, f = d["ma"], d["finance"]
    require([sum(p) for p in zip(m["fos"], m["dfa"], strict=True)] == m["reported_total"], "MA components")
    require(m["dfa_federal_usd"] + m["dfa_state_usd"] == m["dfa"][2], "DFA shares")
    require(all(0 <= a <= n for n, a, _ in [m["fos"], m["dfa"], m["reported_total"]]), "active counts")
    avail = sum(f[k] for k in ["available_grants_temporary_housing_usd", "available_mission_assignments_usd", "available_all_other_usd"])
    require(avail == f["available_obligations_total_usd"], "available obligations")
    require(avail + sum(f[k] for k in ["available_commitments_usd", "expenditures_usd", "funds_available_usd"])
            == f["allocations_total_usd"], "allocations partition")
    end, ma, finance, compiled = (
        datetime.fromisoformat(d[k]) for k in
        ["operational_period_ends", "ma_reported_at", "finance_reported_at", "compiled_at"]
    )
    age_days = (ma.date() - date.fromisoformat(d["declaration_date"])).days
    require(end < ma < finance < compiled and age_days == 140, "dated source chronology")
    require(d["first_public_receipt"] is None, "public receipt not sourced")
    require(not any(d[k] for k in ["signed_transactions_attached",
                                  "closed_net_obligation_verified",
                                  "unique_assignment_ids_attached"]), "unsupported lineage claim")
    return {
        "elapsed_calendar_days": age_days,
        "ma_clock_utc": ma.astimezone(timezone.utc).isoformat(),
        "minutes_ma_to_finance": int((finance - ma).total_seconds()) // 60,
        "minutes_ma_to_compiled": int((compiled - ma).total_seconds()) // 60,
        "report_total_minus_available_ma_usd": m["reported_total"][2] - f["available_mission_assignments_usd"],
        "arithmetic_fos_plus_dfa_federal_usd_not_signed_net": m["fos"][2] + m["dfa_federal_usd"],
        "ma_scope_reported_total_not_active": m["reported_total"][0] - m["reported_total"][1],
        "admitted_decision_time_feature": False,
        "admitted_signed_maturity_target": False,
    }

def main():
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("source.json")
    d = json.loads(p.read_text())
    result = assess(d)
    negatives = {
        "other_declaration": ("disaster", "4680-DR-FL"),
        "receipt_guessed": ("first_public_receipt", d["compiled_at"]),
        "claims_signed_records": ("signed_transactions_attached", True),
        "claims_final_net": ("closed_net_obligation_verified", True),
        "claims_linkable_roster": ("unique_assignment_ids_attached", True),
    }
    for name, (key, value) in negatives.items():
        try:
            assess({**d, key:value})
        except ValueError:
            continue
        raise RuntimeError(name)
    for name, mutator in [
        ("wrong_state_share", lambda x: x["ma"].__setitem__("dfa_state_usd", 0)),
        ("available_substituted_for_total", lambda x: x["ma"]["reported_total"].__setitem__(2, x["finance"]["available_mission_assignments_usd"])),
    ]:
        x = deepcopy(d)
        mutator(x)
        try:
            assess(x)
        except ValueError:
            continue
        raise RuntimeError(name)
    print(json.dumps({**result, "negative_checks":len(negatives)+2}, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
