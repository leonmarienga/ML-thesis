import csv
import hashlib
import json
from fractions import Fraction
from pathlib import Path

evidence = Path("evidence")
for row in csv.DictReader(Path("SOURCES.tsv").open(encoding="utf-8"), delimiter="\t"):
    blob = (evidence / row["file"]).read_bytes()
    assert hashlib.sha1(b"blob " + str(len(blob)).encode() + b"\0" + blob).hexdigest() == row["git_blob"]

s = json.loads((evidence / "STAGE_RESULT.json").read_bytes())
a = json.loads((evidence / "WARNING_CHECK.json").read_bytes())
h, q = s["index_30m"], s["index_off_grid"]
assert not any((s["original_stage_datum_confirmed_by_this_audit"], s["public_receipt_established"],
                s["warning_skill_estimated"], a["stage_read"], a["recipient_time_established"]))
assert a["statuses"] == {"zip_response": 28} and a["gauge_candidate_members"] == 0
assert all(row["members"] == 0 for row in a["exact_captures"])
assert h["at_or_above"] == q["at_or_above"] == 0
rows = list(csv.DictReader((evidence / "SUMMARY.tsv").open(encoding="utf-8"), delimiter="\t"))
assert len(rows) == 15
for w, policy in [("1/4", "222"), ("1/2", "222"), ("1", "111")]:
    assert {r["policy"] for r in rows if r["weight"] == w and r["rule"] in
            {"nominal", "maximin", "minimax_regret"}} == {policy}
p = {r["rule"]: r for r in rows if r["weight"] == "1/2"}
assert {p[r]["ties"] for r in ("nominal","maximin","minimax_regret")} == {"1"}
n, g = p["nominal"], p["subgroup"]
assert all(p["subgroup"][k] == p["overflow"][k] for k in ("policy","min_utility","max_regret","min_missing_utility"))
print("domain\tmetric\tvalue")
for row in [
    ("authentic", "half_hour_observed_slots", h["approved_samples"]),
    ("authentic", "half_hour_expected_slots", 4320),
    ("authentic", "retained_off_grid_slots", q["approved_samples"]),
    ("authentic", "combined_quarter_hour_slots", h["approved_samples"]+q["approved_samples"]),
    ("authentic", "quarter_hour_expected_slots", 8640),
    ("authentic", "half_hour_gap_run_lengths", ",".join(str(r[2]) for r in s["index_30m_gap_runs"])),
    ("authentic", "half_hour_peak_ft", h["peak_ft"]),
    ("authentic", "quarter_hour_peak_ft", q["peak_ft"]),
    ("authentic", "quarter_hour_peak_utc", q["peak_times"][0]),
    ("authentic", "analytic_stage_ft", s["analytic_stage_ft"]),
    ("authentic", "sampled_exceedances", h["at_or_above"]+q["at_or_above"]),
    ("authentic", "empty_product_queries", len(a["exact_captures"])),
    ("fictional", "nominal_dispatch_vector", n["policy"]),
    ("fictional", "missing_group_guard_vector", g["policy"]),
    *(( "fictional", f"{tag}_{key}", r[key])
      for tag,r in (("nominal",n),("guard",g))
      for key in ("min_utility","max_regret","min_missing_utility")),
    ("fictional", "guard_minus_nominal_conditional_floor", Fraction(g["min_missing_utility"])-Fraction(n["min_missing_utility"])),
    ("fictional", "guard_minus_nominal_aggregate_floor", Fraction(g["min_utility"])-Fraction(n["min_utility"])),
]:
    print(*row, sep="\t")
