"""Historical rounded-table arithmetic only; no ledger reads."""
import csv
import json
from pathlib import Path

with Path("SOURCES.csv").open() as f:
    rows = list(csv.DictReader(f))
state, national = rows[:4], rows[4:]
assert set(r["declaration"] for r in state) == {"DR-1602","DR-1603","DR-1604","DR-1605"}
assert {r["episode"] for r in rows} == {"Katrina_2005"}
assert {r["as_of"] for r in rows} == {"2012-01-31"}

def delta(r, key):
    return int(r[f"{key}_including_usd_m"]) - int(r[f"{key}_excluding_usd_m"])

def build(key):
    by_state = {r["declaration"]: delta(r,key) for r in state}
    by_national = {r["scope"]:delta(r,key) for r in national}
    mid = sum(by_state.values())
    assert len(set(by_national.values())) == 1
    n = next(iter(by_national.values()))
    assert max(mid-4,n-1) <= min(mid+4,n+1)
    return {
        "state_printed_cell_difference": by_state,
        "state_difference_outer_bounds_if_nearest_million":
            {dr:[x-1,x+1] for dr,x in by_state.items()},
        "sum_state_printed_differences":mid,
        "national_printed_cell_differences":by_national,
        "joint_episode_outer_bounds_if_nearest_million":[max(mid-4,n-1),min(mid+4,n+1)],
        "state_threshold_counts_under_rounding_sensitivity":{
            str(w): {str(t): [sum(x-w>=t for x in by_state.values()),
                              sum(x+w>=t for x in by_state.values())]
                     for t in (50,200,500)} for w in (1,2)
        },
    }

print(json.dumps({"as_of":"2012-01-31","amount_unit":"USD million",
                  "major_declarations":4,"hazard_episodes":1,
                  "admitted_signed_outcomes":0,"mission_assignments":build("ma"),
                  "all_drf":build("drf")},indent=2))
