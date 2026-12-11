"""Independently verify published CDT arithmetic and UTC anchor consistency."""
import json
from pathlib import Path

a=json.loads(Path("RESULTS.json").read_text())
# Signed offsets computed directly on the local clock without using replay's conversions.
def m(hh,mm):
    return 60*hh+mm
assert m(13,56)+360==m(19,56)==m(14,56)+300
assert a["utc"]["M_start"]==a["utc"]["M24_update"]=="2013-05-20T19:56+00:00"
assert a["utc"]["J31"]=="2011-05-22T22:17+00:00"
p=m(14,40); j=m(17,17)
assert a["first_matched_issue_leads_minutes"]=={
    "Moore_2013":{"touchdown":m(14,56)-p,"reported_city_impact":m(15,16)-p},
    "Joplin_2011":{"touchdown":m(17,34)-j,"reported_city_entry":m(17,36)-j},
}
assert a["moore_initial_nominal_validity_at_reported_city_impact"] is False
assert a["moore_successor_nominal_validity_at_reported_city_impact"] is True
assert a["moore_nominal_window_overlap_minutes"]==m(15,15)-m(15,1)
assert a["moore_emergency_issue_relative_to_reported_city_impact_minutes"]==m(15,16)-m(15,1)
assert a["joplin_invalid_other_cell_lead_to_city_entry_minutes"]==m(17,36)-m(17,9)
assert a["joplin_siren_activation_to_suburbs_minutes_not_receipt"]==m(17,36)-m(17,11)
assert a["bulletin_after_stated_observation_minutes_Moore"]==1
assert a["bulletin_after_touchdown_minutes_Joplin"]==5
assert a["receipt_verified"] is False
print("12 typed clocks, 4 matched issue leads, nominal overlap and non-substitutable clock diagnostics verified.")
