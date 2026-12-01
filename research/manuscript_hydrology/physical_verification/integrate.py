"""Generate a new sibling Markdown manuscript from immutable review/evidence inputs."""
import argparse
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path

HASHES={
    "base":"18baae42d4de22884c5f1105993ee112642894dddc514f309feb70814d1a9a36",
    "hyd":"b4d119f6e41db5e51af5caa4d678adbccd8aac515b1568218c372e031d34c2f6",
    "warn":"86cfcb5c0380aebc71cdcbdebc07b925223d70de46bc558d261ad526c5248f6d",
    "outline":"b7dc6e35e0c8b36d674129e17b3d3e1870cd1b1c9ca0153476a8d4fd9a414172",
    "beryl":"b7e39bdfa36fb1fd653fd0ccfa861f47a999f2088c553d2100fa500b12361c0a",
}
ROOT="https://github.com/leonmarienga/ML-thesis/blob/"
REPORTS={
    "REDUCED":"ce0ef6e0cca197f51104a5d73b1c49b458362557/research/synthetic/ea_test1_dynamic/REPORT.md",
    "HYD":"e4be4bf45f1909521aea2c1b4445c5a237863cde/research/synthetic/ea_test1_comparator/REPORT.md",
    "WARN":"4823cd1264f2387d1d664bcacfaa58090c75ccf6/research/followup_20261128/desmond_warning_clock/REPORT.md",
    "OUTLINE":"eead3380b4070affc5b0f068523de8f1959c3546/research/followup_20261128/carlisle_flood_outline/REPORT.md",
    "BERYL":"79ba34d4b754660206c6aece8a4a57bdf2414639/research/followup_20261128/beryl_native/REPORT.md",
}
def require(x,msg):
    if not x: raise ValueError(msg)

def insert_before(s,anchor,value):
    mark="\n"+anchor+"\n"
    require(s.count(mark)==1,"Not exactly one destination: "+anchor)
    return s.replace(mark,"\n"+value+"\n\n"+anchor+"\n",1)

def fmt(x,places=2):
    return f"{Decimal(str(x)).quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP):,.{places}f}"

def mm(x):
    return fmt(Decimal(x)*1000)

def duration(s):
    h,r=divmod(s,3600)
    m,s=divmod(r,60)
    return (f"{h} h " if h else "")+f"{m} min {s} s"

def build(paths):
    data={k:paths[k].read_bytes() for k in HASHES}
    require(all(hashlib.sha256(data[k]).hexdigest()==v for k,v in HASHES.items()),"input fingerprint mismatch")
    source=data["base"].decode()
    h,w,o,b=(json.loads(data[k]) for k in ("hyd","warn","outline","beryl"))
    require(h["minute_pairs_checked_per_probe"]==1201 and h["web_hourly_depth_agreements_west"]==h["native_hourly_depth_agreements_east"]==42,"comparator alignment")
    severe=[r["ods_local_clock"] for r in w["archive_rows"] if r["kind"]=="Severe Flood Warning"]
    require(len(severe)==2 and severe[0]==severe[1] and len(w["areas"])==2 and not w["verified_individual_receipt_times"],"warning identities")
    require(o["feature_id"]=="Recorded_Flood_Outlines.26355" and o["shape_valid_in_both_crs"],"footprint identity")
    require(not b["stage_zero_missing_count"] and b["headers"]["stage"]["missing_count_field"]==255,"stage IV rejection changed")
    require(b["flow"]["exact_hour_approved"]==b["flow"]["exact_hour_expected"]==72,"USGS counts")
    c=w["contact_counts"]["011FWFNC3D"]
    rows=[]
    for x,p in h["probes"].items():
        rows.append(f'| {x} m | {p["reduced_first_min"]} / {p["fv1_first_min"]} | {p["joint_wet_minutes"]:,} | {mm(p["joint_mae_m"])} | {mm(p["joint_max_abs_m"])}, {p["joint_max_first_min"]} | +{mm(p["final_signed_reduced_minus_fv1_m"])} |')
    appendix=Path(__file__).with_name("appendix_template.md").read_text().strip()
    fields={k:ROOT+v for k,v in REPORTS.items()}
    fields.update({"TABLE":"\n".join(rows),"PAIRS":f"{2*h['minute_pairs_checked_per_probe']:,}","ISSUE":severe[0].split("T")[-1],
        "RICK":duration(w["areas"]["011FWFNC3C"]["Severe Flood Warning_seconds_to_printed_minute_anchor"]),
        "CITY":duration(w["areas"]["011FWFNC3D"]["Severe Flood Warning_seconds_to_printed_minute_anchor"]),
        "ENDS_OK":f"{c['success']:,}","ENDS_TOTAL":f"{c['endpoints']:,}","CUSTOMERS":f"{c['registered_customers']:,}",
        "AREA":fmt(Decimal(str(o["whole_source_feature_area_m2"]))/10**6),
        "FLOW":f"{b['flow']['exact_hour_approved']}/{b['flow']['exact_hour_expected']}",
        "FIELD":str(b['headers']['stage']['missing_count_field'])})
    for k,v in fields.items():
        require(appendix.count("@"+k+"@")==1,"appendix token "+k)
        appendix=appendix.replace("@"+k+"@",v)
    prefix="Process and implementation evidence revision, 1 December 2026 (manuscript source; not formal submission)"
    require(source.count(prefix)==1,"edition identity")
    source=source.replace(prefix,"Physical verification revision, 2 December 2026 (manuscript source; not formal submission)",1)
    for anchor,section in {
        "## List of figures":"- [Appendix N Physical verification: terrain, time and observed quantities](#appendix-n-physical-verification-terrain-time-and-observed-quantities)",
        "## Chapter 1 Introduction":"- **N1.** Controlled same-bed hydraulic comparison at the two native probes",
        "## Chapter 4 Results":"### 3.12 Physical verification on compatible supports\n\nThe study uses a constructed hydraulic case to test whether a reduced model retains wetting history, with a separately published full solver as a comparator. It checks underlying terrain, boundary conditions and native probe cells before comparing time series. A separate source audit tests whether archive issue times, observed extent and nominal forecast windows can actually establish the measurement and time support needed for decision use (Appendix N).",
        "## Chapter 5 Discussion and limitations":"### 4.12 Controlled hydraulic dynamics and archive admission\n\nThe reduced and full solvers retained water in the isolated pond in the benchmark, but the reduced series reached the common wet criterion 3 and 8 saved minutes later at the two probes. The published display cells did not match the native probe cells; the comparison used the latter. The Carlisle footprint and warnings describe different parts of Desmond without creating independent test cases. The locked Beryl rainfall/discharge candidate was not scored because the Stage IV completeness check failed (Appendix N).",
        "## Chapter 6 Conclusion":"### 5.5 What same-bed agreement does not establish\n\nA fixed terrain and forcing isolate one controlled configuration, not unmeasured catchment behavior. Similar final levels can coexist with material timing and transient discrepancies. Likewise, a mapped footprint does not show where water was deep and a warning issue is not receipt. The model comparison therefore tests consistency with a reference implementation under declared conditions; real-event transfer and decision eligibility still require different data.",
        "## References":"The same-bed comparison checks dynamic behavior in a controlled setting. It does not promote the reduced model as a real-event forecast, establish public warning lead, or change the funding and service conclusions.",
        "## Appendix B Allocation frontier":"Appendix N links to its own verified evidence and scripts. The formatted Process and Implementation review package and its notebooks stop at Appendix M; the new source-only revision does not claim to re-run the full external hydraulic solver or extend that packaged notebook.",
    }.items():
        source=insert_before(source,anchor,section)
    return (source.rstrip()+"\n\n"+appendix+"\n").encode("utf-8")

def main():
    p=argparse.ArgumentParser()
    for k in HASHES:
        p.add_argument(k,type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    require(a.output.resolve().parent==a.base.resolve().parent and not a.output.exists(),"Build a new sibling edition")
    a.output.write_bytes(build(vars(a)))

if __name__=="__main__": main()
