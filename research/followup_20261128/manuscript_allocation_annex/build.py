"""Add the allocation evidence annex without modifying the delivered manuscript."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from statistics import fmean

URL = "https://github.com/leonmarienga/ML-thesis"
R = "research/followup_20261128"
U = "5bfb52550c8264cc1e1fc4229f1d0c5813070e0a"
B = "5808624be458cc2d85c4754a516fce30312bb1d7"
V = "82289b54414564adc0fafc9d194db7c5b3360494"
INPUTS = {
    "base": {"sha256":"c71dc52aab2f17fb24456448ff14c25fef81758583bd6b4e1536ae026c0d9470",
             "origin":f"{URL}/tree/0bba4b3bc28af52ce9b17fe80eeba236b73bcab0/{R}/manuscript_physical_annex"},
    "cases.csv": {"sha256":"0a70752065401259fbc4b2b8020aef28bf4709f5add17ea6d269d80a00db12f7",
                  "origin":f"{URL}/tree/{U}/{R}/request_undercount", "method":"regenerated cases.csv"},
    "summary.json": {"sha256":"adb436c8937e2d05884ec5721b1fc4031567caa262fe248691284f1d394cc8cc",
                     "origin":f"{URL}/blob/{U}/{R}/request_undercount/summary.json"},
    "bounds.csv": {"sha256":"f330eb115543688732de0b85d7fd315bf07e8b6cd31f157da4d156c5a7b7db5e",
                   "origin":f"{URL}/blob/{B}/{R}/completeness_bounds/summary.csv"},
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read(folder):
    data = {}
    for name,spec in INPUTS.items():
        raw = (folder/name).read_bytes()
        if digest(raw) != spec["sha256"]:
            raise ValueError(f"Input hash mismatch: {name}")
        data[name] = raw.decode("utf-8")
    return data


def edit_exact(text, anchor, new):
    if text.count(anchor) != 1:
        raise ValueError(f"Non-unique manuscript anchor: {anchor!r}")
    return text.replace(anchor,new,1)


def build(data):
    source = list(csv.DictReader(io.StringIO(data["cases.csv"])))
    ranks = json.loads(data["summary.json"])
    bounds = {row["regime"]:row for row in csv.DictReader(io.StringIO(data["bounds.csv"])) if row["seed"] == "all"}
    if len(source)!=3360 or any(int(row["n"])!=300 for row in bounds.values()):
        raise ValueError("Unexpected experiment sizes")
    fields = ("overall","high_vulnerability","least_served","reported_least_served")
    study = {}
    expected = (("Full reporting","full","0"),("25% uniform loss","uniform","0.25"),("25% access-concentrated loss","access","0.25"))
    for label,method,severity in expected:
        rows = [x for x in source if (x["policy"],x["floor"],x["mechanism"],x["severity"])==("maxmin","0",method,severity)]
        worlds = {(x["phase"],x["family"],x["case"],x["regime"]) for x in rows}
        if len(rows)!=48 or len(worlds)!=48 or (study and worlds!=first):
            raise ValueError("Rosters do not match")
        first=worlds
        study[label] = [100*fmean(float(row[k]) for row in rows) for k in fields]
    full,uniform,access=study.values()
    diff=[a-u for a,u in zip(access,uniform)]
    if abs(diff[2]-100*ranks["primary_access_minus_uniform_reachable_floor"])>1e-8:
        raise ValueError("Primary contrast mismatch")
    lo,hi=[100*x for x in ranks["bootstrap_95"]]
    rank_access=[(x["reversals"],x["rank_pairs"]) for x in ranks["rank_summary"] if x["mechanism"]=="access"]
    assert len(rank_access)==3 and all(n==2160 for _,n in rank_access)
    t15=["| Reporting assumption | Underlying overall | Underlying high-vulnerability | Underlying least-served | Reported least-served |",
         "| --- | ---: | ---: | ---: | ---: |"]
    for label,row in study.items():
        t15.append("| "+label+" | "+" | ".join(f"{x:.2f}%" for x in row)+" |")
    t16=["| Hidden need regime | Report-only policy | Ceiling-aware policy | Difference (pp) | Better / tied / worse | Lower endpoint failures, A / B |",
         "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for k,label in (("valid","Valid, random interior"),("boundary","Valid, all ceilings reached"),("invalid","Extra need, bound may be exceeded")):
        row=bounds[k]
        wins=" / ".join(row[x] for x in ("B_better","tied","B_worse"))
        t16.append(f"| {label} | {100*float(row['A_floor']):.2f}% | {100*float(row['B_floor']):.2f}% | {100*float(row['B_minus_A_floor']):+.2f} | {wins} | {row['A_failure']} / {row['B_failure']} |")
    annex=f"""## Appendix F Incomplete requests and simulated minimum service

### F.1 Matched request-undercount stress test

The [matched test]({URL}/tree/{U}/{R}/request_undercount) held the 48 two-stage synthetic worlds and the ten tested policy/floor settings fixed. Uniform and access-concentrated loss removed the same volume at each stage and in planning branches. The latter assigns more missing requests to lower-capacity routes. The optimizer used masked requests; only the evaluator knew underlying need. Initial stock, transport and loss constraints did not change. The no-undercount control matched all 480 frozen world-policy scores on six outputs. No zone with positive need was closed for every relevant stage.

**Table T15.** Unchanged max-min objective without an added floor constraint, 48 matched synthetic worlds; entries average the world-level ratios.

{chr(10).join(t15)}

At 25% loss, access-concentrated relative to uniform loss reduced the underlying least-served share by {abs(diff[2]):.2f} percentage points (descriptive paired scenario-bootstrap 95% interval {lo:.2f} to {hi:.2f}), even though the reported least-served share rose {diff[3]:.2f} points. The latter uses only the visible requests. At loss levels of 10%, 25% and 40%, respectively, {', '.join(str(x) for x,_ in rank_access)} of 2,160 within-world policy pairs reversed their ordering between denominators. The pairs share worlds and are not independent trials. This tests a simulated missingness pattern, not a real reporting mechanism or a new cohort of disasters.

### F.2 When an explicit ceiling supplies a sharp bound

The [separate single-stage fixture]({URL}/tree/{B}/{R}/completeness_bounds) made no use of the preceding worlds. Suppose positive reports R_i undercount true need D_i and an external ceiling U_i is credible for every zone. For feasible dispatch x and the modeled potential service fraction min(1, x_i / D_i), evaluation at U gives the sharp lower floor and evaluation at R the sharp upper floor over the product set R_i ≤ D_i ≤ U_i. Each ratio decreases as need increases, and both corners are allowed. If any zone can have arbitrarily large need, a finite dispatch gives a floor with infimum zero. This statement assumes no unmodeled delivery loss and is not a lower bound on actual relief delivered.

**Table T16.** Mean modeled least-served shares in 300 independently generated three-zone synthetic worlds. Both policies see the same dispatch constraints; the ceiling-aware policy maximizes the worst covered fraction under the declared ceilings. The two fixed dispatches per world are evaluated in all three regimes. Counts are per world, not people.

{chr(10).join(t16)}

The worst-case result is partly by construction and is not independent support for field use. The ceiling-aware policy attempted 15 certifications of a 50% service floor and two were false in the extra-hidden-need arm. The added need exceeded a ceiling in 103 of 300 worlds; not all such worlds had an incorrect lower floor because another zone could still set the minimum. A real system without independently supported ceilings and actual delivery verification should not certify a positive service floor. The [offline companion]({URL}/tree/{V}/{R}/undercount_viewer) shows both denominators without estimating missing requests from user data. Browser-based interaction and exposure in Chromium's accessibility tree do not establish spoken screen-reader behavior, user-study results or field effectiveness.
"""
    anchors={
        "- [Appendix D Implemented formulations](#appendix-d-implemented-formulations)":"\n- [Appendix E Retrospective physical records and decision-time provenance](#appendix-e-retrospective-physical-records-and-decision-time-provenance)\n- [Appendix F Incomplete requests and simulated minimum service](#appendix-f-incomplete-requests-and-simulated-minimum-service)",
        "- **T14.** Forecast/advisory archive timing feasibility by fixed cutoff":"\n- **T15.** Reported and underlying service under matched request undercount\n- **T16.** Service-floor bounds under valid and misspecified ceilings",
    }
    for heading,body in {
        "### 3.5 Allocation, legacy reinforcement learning and research interface":"The follow-up in Appendix F separates the requests visible to a simulated dispatcher from underlying need known only to the evaluator. It tests equal-volume reporting losses under unchanged logistics and, in a distinct three-zone experiment, evaluates lower service bounds whose validity depends on externally justified limits to missing need.",
        "### Simulated allocation":f"Appendix F shows that incomplete reports can reverse apparent improvements: the locked 25% undercount example lost {abs(diff[2]):.2f} points on the underlying least-served measure while gaining {diff[3]:.2f} points on the reported-request measure. A separate bounded-need fixture passed its conditional mathematical guarantee when ceilings held, not when assumptions were violated.",
        "## Chapter 5 Discussion and limitations":"For RQ4, comparing service floors requires knowing which need enters the denominator. Reporting-only fractions can be optimistic when inaccessible places are less able to report. Bounds can help distinguish such optimism from guaranteed modeled coverage, but only if need ceilings and dispatch-to-delivery assumptions are credible; neither was empirically established here.",
        "## Chapter 6 Conclusion":"The allocation follow-up identifies a condition for interpreting simulated minimum service: reported requests alone cannot certify a positive floor when missing need has no verified finite bound."
    }.items():
        anchors[heading]="\n\n"+body
    prior=data["base"]
    revised=prior
    for anchor,addition in anchors.items():
        revised=edit_exact(revised,anchor,anchor+addition)
    separator="\n\n"
    result=revised+separator+annex
    reverted=result.removesuffix(separator+annex)
    for anchor,addition in reversed(anchors.items()):
        reverted=edit_exact(reverted,anchor+addition,anchor)
    if reverted!=prior:
        raise ValueError("Unable to recover exact earlier manuscript")
    return {"APPENDIX_F.md":annex,"THESIS_ALLOCATION_FOLLOWUP.md":result}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("inputs",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    outputs=build(read(args.inputs))
    args.output.mkdir()
    for name,contents in outputs.items():
        (args.output/name).write_bytes(contents.encode())
    manifest = {"inputs":INPUTS,"outputs":{name:digest(contents.encode()) for name,contents in outputs.items()}}
    (args.output/"manifest.json").write_bytes((json.dumps(manifest,sort_keys=True,indent=2)+"\n").encode())
