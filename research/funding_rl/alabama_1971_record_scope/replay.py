"""Arithmetic and evidence type checks; no model input, protected or individual data."""
from datetime import date
from pathlib import Path
import json

s=json.loads(Path(__file__).with_name("EVIDENCE.json").read_text())
d=s["declaration_context"]
h=s["hud"]
pa=s["jefferson_pa"]
f=s["drf"]

def mag(token):
    if token=="-":
        return None
    if not (token.startswith("(") and token.endswith(")")):
        raise ValueError("unexpected display token")
    return int(token[1:-1].replace(",",""))
def days(a,b):
    return (date.fromisoformat(b)-date.fromisoformat(a)).days
def band(amount):
    return 1+sum(amount>=b for b in (100_000,1_000_000,50_000_000,200_000_000,500_000_000))

assert h["signed_initial_usd"] is None and h["closed_net_usd"] is None
assert set(s["regional_testimony"]["states"])!=set(r.split("-")[1] for r in f["portfolio_appendix_b_july"])
a,b=map(mag,f["alabama_print"])
net=pa["gross_award_usd"]-pa["insurance_reduction_usd"]
assert net==pa["net_award_usd"]
need=(h["owner_unmet_tenths_usd_million"]+h["rental_unmet_tenths_usd_million"])*100_000
pend=f["portfolio_appendix_d_july"]
x={
 "emergency_to_major_effective_days":days(d["emergency_effective"],d["major_effective"]),
 "major_effective_to_notice_days":days(d["major_effective"],d["major_notice"]),
 "major_effective_to_hud_artifact_days":days(d["major_effective"],h["artifact_date"]),
 "hud_unmet_units_sum": h["owner_units"]+h["rental_units"],
 "hud_approx_unmet_usd":need,
 "jefferson_pa_net_award_usd":net,
 "alabama_rounded_prior_vintage_magnitude_change_usd_million":b-a,
 "alabama_fy2019_numeric_cells":sum(mag(x) is not None for x in f["alabama_current_year_display"]),
 "portfolio_reported_declaration_count":len(f["portfolio_appendix_b_july"]),
 "portfolio_rounded_prior_sum_usd_million":sum(map(mag,f["portfolio_appendix_b_july"].values())),
 "portfolio_rounded_prior_print_usd_million":mag(f["portfolio_appendix_b_prior_group_july_print"]),
 "portfolio_july_obligation_minus_expenditure_usd_million":pend["obligations"]-pend["expenditures"],
 "illustrative_wrong_endpoint_bands":{"county_public_assistance":band(net),
                                     "hud_housing_need":band(need),"alabama_drf_prior":band(b*1_000_000)},
 "admitted_target_rows":0
}
print(json.dumps(x,sort_keys=True,indent=2))
