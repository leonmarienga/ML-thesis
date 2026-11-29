"""Integrate the verified rainfall case series into the optional thesis source."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean, median
import subprocess
from urllib.parse import unquote, urlsplit

PIN="175e84637895e9c189915037ac20a120feffa0ad"
GH="https://github.com/leonmarienga/ML-thesis/blob/"
R="research/followup_20261128/"
PRIOR="manuscript_integrated_arrival/"
WEATHER="hrrr_areal_cohort/"
INPUTS={
    "prior.md":(PRIOR+"edition/THESIS_ALLOCATION_ARRIVAL_FOLLOWUP.md","bc5c1071d9845567b728a3391e5b34b6943fa73d6d30479bc72bc25b429083b7"),
    "prior_checks.json":(PRIOR+"source_checks.json","deab7cc2c2f3979fba9a389eb81733704f5dd9760bcf8f3625381ae75003b6c4"),
    "scores.json":(WEATHER+"scores.json","102e4ecbe44f5235889b7110939da7d470813e17e33e97db43e77b8a049624bc"),
    "verification.json":(WEATHER+"verification.json","4a4b837cac324de2121d5a795539b2184e3000176b8dc2947c24c9574815e5f4"),
    "roster.csv":(WEATHER+"roster.csv","aa2bd3ab61e9aba5852e74e6e24c501f41680e411b7f71d65f2e1b5a4e18dc42"),
}
TITLE="Appendix H Archived cyclone rainfall on common land support"
ANCHOR="appendix-h-archived-cyclone-rainfall-on-common-land-support"

def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def read(folder,name):
    b=(folder/name).read_bytes()
    check(sha256(b).hexdigest()==INPUTS[name][1],f"Input hash mismatch: {name}")
    return b.decode("utf-8")

def link(path):
    return GH+PIN+"/"+R+path

def replace_one(source,a,b):
    check(source.count(a)==1,f"Nonunique insertion anchor: {a}")
    return source.replace(a,b,1)

def nodes(x):
    if isinstance(x,dict):
        if "t" in x: yield x
        for v in x.values(): yield from nodes(v)
    elif isinstance(x,list):
        for v in x: yield from nodes(v)

def structure(text):
    source=json.loads(subprocess.check_output(["pandoc","-f","gfm","-t","json"],input=text.encode()))
    headings=[]; anchors=set(); relative=set(); images=set(); tables=0
    for n in nodes(source):
        role=n["t"]
        if role=="Header": headings.append(n["c"][1][0])
        if role=="Table": tables+=1
        if role in ("Link","Image"):
            u=urlsplit(n["c"][-1][0])
            if u.scheme or u.netloc: continue
            if u.path:
                relative.add(unquote(u.path))
                if role=="Image": images.add(unquote(u.path))
            elif u.fragment: anchors.add(unquote(u.fragment))
    check(all(headings.count(x)==1 for x in anchors),"Unresolved internal anchor")
    return headings,anchors,relative,images,tables

def fmt(number,signed=False):
    return (f"{number:+.2f}" if signed else f"{number:.2f}").replace("-","−")

def build(folder):
    data={n:read(folder,n) for n in INPUTS}
    base=data["prior.md"]
    prior=json.loads(data["prior_checks.json"])
    scores=json.loads(data["scores.json"])
    tests=json.loads(data["verification.json"])
    roster=list(csv.DictReader(data["roster.csv"].splitlines()))
    cases={r["case_id"]:r for r in scores["cases"]}
    verified={r["case_id"]:r for r in tests["checked_complete_cases"]}
    check(len(roster)==len(cases)==len(verified)==8 and tests["primary_aggregate_checked"],"Incomplete scoring evidence")
    check({r["case_id"] for r in roster}==cases.keys()==verified.keys(),"Roster mismatch")
    rows=[]; differences=[]; abs_candidate=[]; abs_baseline=[]; cells=0
    for item in roster:
        k=item["case_id"]
        case,test=cases[k],verified[k]
        n=case["common_valid_centers"]
        check(case["status"]=="complete" and case["common_valid_fraction"]==1 and n==test["checked_common_centers"]
              and test["max_mean_discrepancy_mm"]<=1e-9,"Footprint or score parity broken")
        cells+=n
        c,b,o=(case[x] for x in ("forecast_mm","persistence_mm","stage_iv_mm"))
        abs_candidate.append(abs(c-o)); abs_baseline.append(abs(b-o))
        d=abs(c-o)-abs(b-o)
        check(abs(d-case["candidate_minus_persistence_absolute_error_mm"])<=1e-9,"Storm contrast mismatch")
        differences.append(d)
        rows.append(f"| {item['name']} {k[-4:]} | {n:,} | {fmt(c)} | {fmt(b)} | {fmt(o)} | {fmt(d,True)} |")
    agg=scores["primary_aggregate"]
    delta=fmt(fmean(differences),True)
    med=fmt(median(differences),True)
    err1,err0=(fmt(fmean(x)) for x in (abs_candidate,abs_baseline))
    wins=sum(d<-.01 for d in differences)
    ties=sum(abs(d)<=.01 for d in differences)
    loo=[fmean(differences[:i]+differences[i+1:]) for i in range(len(differences))]
    check(agg["n"]==8 and agg["wins_ties_losses"]==[wins,ties,8-wins-ties]
          and abs(agg["median_mm"]-median(differences))<=1e-9 and abs(agg["mean_candidate_minus_persistence_absolute_error_mm"]-fmean(differences))<=1e-9
          and all(abs(a-b)<=1e-9 for a,b in zip(agg["leave_one_storm_out_mean_range_mm"],(min(loo),max(loo)))),"Aggregate mismatch")
    ian=cases["AL092022"]
    miss=fmt(ian["forecast_error_mm"],True)
    loss=fmt(ian["candidate_minus_persistence_absolute_error_mm"],True)
    body=f"""## {TITLE}

### H.1 Design and eligibility

The [locked study]({link(WEATHER+"PROTOCOL.md")}) compared archived High-Resolution Rapid Refresh (HRRR) second-day rainfall with National Weather Service Stage IV in eight named Atlantic storm families from 2021 to 2024. It excluded the Helene discovery case. Each family used the UTC 12-to-12 day containing the summary time of its selected National Hurricane Center landfall bulletin. The HRRR 12 UTC run initialized 24 hours before the target day. The candidate subtracts the same-run cumulative 24-hour field from the cumulative 48-hour field. The comparator repeats the 24-hour **forecast** amount into the target day. It uses no later observed rainfall.

All three fields were compared at common valid 2 km land-mesh centers within a 50 km disk around the nominal bulletin position. The shoreline mask, centers and weather-source metadata were frozen before evaluating rainfall. This is a retrospective selection of location and period, not a claim that the evaluation area was known when the model run began. Stage IV is a retrospective multisensor analysis, not error-free ground truth. The case series uses no FY2025 outcomes.

### H.2 Results

**Table T18.** Mean rainfall on the common land support, by storm family. Delta is candidate absolute error minus comparator absolute error of the storm's areal mean. All rainfall and error quantities are in millimetres. Negative delta favors the candidate.

| Storm | Centers | HRRR 24–48 h | Forecast persistence | Stage IV | Delta |
| --- | ---: | ---: | ---: | ---: | ---: |
{chr(10).join(rows)}

All eight cases passed the matching and land-support gates. They were weighted equally: mean absolute error was {err1} mm for HRRR and {err0} mm for persistence, with a paired mean difference of {delta} mm and median difference of {med} mm. The candidate was closer in {wins} of eight storms. Ian was worse by {loss.lstrip("+")} mm; its signed HRRR error was {miss} mm. The leave-one-storm-out means ranged from {fmt(min(loo))} to {fmt(max(loo))} mm. This range describes how individual storms influence the series, not inferential uncertainty on a broader population. A separate nearest-neighbor warp matched the native-cell calculations on {cells:,} common centers and all 24 areal means. The check validates implementation, not independent storms. See the [full result and replay]({link(WEATHER+"RESULTS.md")}).

### H.3 Limits of transfer

The simple persistence comparator often had little forecast rainfall in the preceding window; the comparison is not evidence against a stronger dynamical benchmark. The purposive cohort does not represent all tropical cyclones or all locations, and areal averaging can hide displacement and local extremes. The archive checks do not establish exact first-public release or receipt of the two HRRR fields. A defensible operational evaluation would require a prospective spatial rule, a verifiable availability clock, a stronger comparator and a separately locked storm cohort. No flood-flow, damage, obligation, need or allocation endpoint was evaluated.
"""
    inserts={
        "- [Appendix G Conditional service loss after dispatch](#appendix-g-conditional-service-loss-after-dispatch)":"\n- ["+TITLE+"](#"+ANCHOR+")",
        "- **T17.** Mean least-served-zone coverage under modeled post-dispatch loss":"\n- **T18.** Archived cyclone rainfall on common land support",
        "### 3.4 Hazard linkage and simulation-informed transfer":"\n\nAppendix H compares fixed-lead archived cyclone rainfall with a matched retrospective precipitation analysis on common land support. The evaluation anchor is used for scoring only; it is not a forecast input or proof of decision-time availability.",
        "### Physical observations and synthetic experiments":f"\n\nIn the eight-storm case series in Appendix H, archived HRRR second-day rainfall had a mean absolute error of {err1} mm versus {err0} mm when the earlier same-run forecast amount was repeated. Ian was the exception. This scoped comparison does not promote a funding feature.",
        "## Chapter 5 Discussion and limitations":"\n\nThe rainfall case series illustrates why a physical-source result and an operational result must remain separate. It compares two archived precipitation quantities on retrospective footprints, not what was available to responders or what rainfall implied for supply allocation.",
        "## Chapter 6 Conclusion":"\n\nThe archived rainfall comparison supports further physical verification against stronger baselines. Its scope does not extend to hydraulic response, forecast availability to decision-makers, or the prediction of obligations.",
    }
    source=base
    for anchor,extra in inserts.items():
        source=replace_one(source,anchor,anchor+extra)
    suffix="\n\n"+body
    source+=suffix
    back=source.removesuffix(suffix)
    for anchor,extra in reversed(list(inserts.items())):
        back=replace_one(back,anchor+extra,anchor)
    check(back==base,"Exact prior could not be recovered")
    old,new=structure(base),structure(source)
    check(old[1]==set(prior["internal_anchors"]) and len(old[2])==prior["relative_dependencies"]
          and len(old[3])==prior["figure_count"],"Unexpected previous structure")
    check(new[1]==old[1]|{ANCHOR} and new[2:4]==old[2:4] and new[4]==old[4]+1
          and new[0].count(ANCHOR)==1 and sum(x.startswith("chapter-") for x in new[0])==6
          and sum(x.startswith("appendix-") for x in new[0])==8,"Unexpected new structure")
    return body,source,{"headings_added":4,"relative_dependencies":len(new[2]),"figures":len(new[3]),"rendered_tables":new[4],
                        "insertions":len(inserts),"base_exactly_restored":True,"a4_or_word_render_verified":False}

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("inputs",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    body,source,meta=build(a.inputs)
    a.output.mkdir()
    artifacts={"APPENDIX_H.md":body,"THESIS_PHYSICAL_ALLOCATION_FOLLOWUP.md":source}
    for file,data in artifacts.items():
        (a.output/file).write_bytes(data.encode())
    manifest={"source_commit":PIN,"inputs":{n:{"path":R+path,"sha256":h} for n,(path,h) in INPUTS.items()},
        "outputs":{n:sha256(s.encode()).hexdigest() for n,s in artifacts.items()},"checks":meta}
    (a.output/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
