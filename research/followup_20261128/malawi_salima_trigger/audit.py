"""Check evidence typing; do not resolve conflicting dates or infer causal effects."""
from datetime import date
from decimal import Decimal as D
import json
from pathlib import Path

def run(e):
    assert e["operation"]=="MDRMW023"
    t=e["reported_trigger"]; s=e["selection"]; c=e["clocks"]; p=e["planned"]; u=e["later_update"]
    assert t=={"readiness":"reported_met","activation":"reported_met",
               "independent_replay":"blocked_missing_raw_inputs","raw_inputs_available":False}
    assert s["type"]=="prioritization" and s["trigger_exception_reported"] is False
    for k,v in c.items():
        if k.endswith("date"):
            date.fromisoformat(v)
    dates=[c["notice_reported_trigger_date"],c["update_cover_reported_trigger_date"]]
    assert len(set(dates))==2 and c["event_trigger_time_verified"] is None
    assert c["initial_public_receipt_verified"] is None
    assert p["notice_cash_table"]["unit"] != p["notice_cash_detail"]["unit"]
    assert u["cash_implementation"]=="reported_not_implemented" and u["cash_achieved"]==0
    assert u["extension_approval"] is None
    disbursed=u["disbursed_early_action_chf"]+u["disbursed_ready_preposition_chf"]
    plans=sum(p[k] for k in ("readiness_chf","prepositioning_chf","early_action_chf"))
    itemized=sum(map(D,u["category_expenditures_chf"]))
    assert disbursed-u["reported_spent_chf"]==u["reported_balance_chf"]
    return {"conflicting_trigger_dates":dates,
            "publication_delay_or_lead_time_minutes":None,"raw_trigger_replayed":False,
            "cash_planned_households_later_update":u["cash_household_target"],
            "cash_achieved_later_update":u["cash_achieved"],
            "original_budget_component_sum_chf":plans,
            "original_budget_component_minus_cover_chf":plans-p["total_program_chf"],
            "reported_total_disbursed_chf":disbursed,
            "reported_balance_chf":u["reported_balance_chf"],
            "visible_categories_subtotal_chf":str(itemized),
            "narrative_spend_minus_visible_categories_chf":str(D(u["reported_spent_chf"])-itemized)}

if __name__=="__main__":
    print(json.dumps(run(json.loads(Path("evidence.json").read_text())),indent=2,sort_keys=True))
