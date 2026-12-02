"""Check Appendix N derived quantities from four archived receipts, not raw archives."""
from datetime import datetime
from decimal import Decimal as D
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

PINS = {
    "fv1.json": "b4d119f6e41db5e51af5caa4d678adbccd8aac515b1568218c372e031d34c2f6",
    "footprint.json": "b7dc6e35e0c8b36d674129e17b3d3e1870cd1b1c9ca0153476a8d4fd9a414172",
    "warning.json": "86cfcb5c0380aebc71cdcbdebc07b925223d70de46bc558d261ad526c5248f6d",
    "beryl.json": "b7e39bdfa36fb1fd653fd0ccfa861f47a999f2088c553d2100fa500b12361c0a",
}

def require(ok, label):
    if not ok:
        raise ValueError(label)

def check(root):
    files = {}
    for name, pin in PINS.items():
        raw = (root / name).read_bytes()
        require(sha256(raw).hexdigest() == pin, name)
        files[name] = json.loads(raw)
    fv, geo, clk, b = (files[k] for k in PINS)
    t = {}
    for x, r in sorted(fv["probes"].items()):
        t[x] = [
            r["reduced_first_min"] - r["fv1_first_min"],
            r["joint_wet_minutes"],
            *[str((D(r[key])*1000).quantize(D(".01"))) for key in
              ("joint_mae_m", "joint_max_abs_m", "final_signed_reduced_minus_fv1_m")],
            r["joint_max_first_min"],
        ]
    require(t == {"400": [3, 1136, "6.26", "37.54", "4.70", 167],
                  "600": [8, 1094, "6.43", "41.93", "4.70", 108]}, "table N1")
    a = sum(map(D, geo["component_areas_m2"]))
    require(abs(a-D(geo["whole_source_feature_area_m2"])) < D(".000020")
            and (a/10**6).quantize(D(".01")) == D("14.20"), "summed area")
    seconds = {}
    for row in clk["archive_rows"]:
        if row["kind"] == "Severe Flood Warning":
            key = row["area_code"]
            issue = datetime.fromisoformat(row["ods_local_clock"])
            limit = datetime.fromisoformat(clk["areas"][key]["threshold_reported_to_minute"])
            require(issue.time().isoformat() == "17:34:38", "warning issue")
            seconds[key] = int((limit-issue).total_seconds())
    require(seconds == {"011FWFNC3C": 622, "011FWFNC3D": 24022}, "nominal lead times")
    city = clk["contact_counts"]["011FWFNC3D"]
    require(F(city["success"],city["endpoints"]) == F(8,11)
            and city["success"]+city["unsuccessful"] == city["endpoints"]
            and clk["verified_individual_receipt_times"] is None, "endpoint scope")
    h = b["headers"]
    require(h["f24"]["end"] == h["stage"]["start"] and h["f48"]["end"] == h["stage"]["end"], "matched interval")
    observed = int.from_bytes(bytes.fromhex(h["stage"]["section4_hex"])[42:46], "big")
    require(observed == h["stage"]["missing_count_field"] == 255 and b["stage_zero_missing_count"] is False,
            "predeclared completeness rule")
    require(b["flow"]["exact_hour_approved"] == b["flow"]["exact_hour_expected"] == 72,
            "hourly approved anchors")
    return {"table_n1": t, "summed_footprint_km2": str((a/10**6).quantize(D(".01"))),
            "seconds_to_printed_minute": seconds, "approved_hourly_anchors": 72, "stage_iv_header_field": observed,
            "scope": "Four pinned derived receipts; no native model or archive rerun, receipt clock or field skill."}

if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent), indent=2,sort_keys=True))
