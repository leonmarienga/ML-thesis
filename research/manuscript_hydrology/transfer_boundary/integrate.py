"""Build a manuscript review candidate while retaining the exact Appendix Q parent."""
from collections import Counter
import csv
from hashlib import sha1, sha256
from pathlib import Path
from io import StringIO
import json
import sys

PARENT="f585940e77d0564dd3481138eda0c79a3dd3ad6aa1c619a3f1f36075e0ee2285"
ORIGIN="https://github.com/leonmarienga/ML-thesis/blob/"

def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def integrate(p,folder,out):
    baseline=p.read_bytes()
    check(sha256(baseline).hexdigest()==PARENT,"Appendix Q source differs")
    spec=json.loads(Path(__file__).with_name("evidence.json").read_text())
    data={}
    links={}
    for path, digest in spec["files"].items():
        name=Path(path).name
        raw=(folder/path).read_bytes()
        check(sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==digest,"Evidence differs: "+path)
        data[name]=raw.decode()
        links[name]=ORIGIN+spec["source_commit"]+"/"+path
    overlay=json.loads(data["OVERLAY.json"])
    n=len(overlay)
    dispositions=Counter(r["disposition"] for r in overlay)
    purged=dispositions["PURGE_TOGETHER"]
    sets=len({r["set_id"] for r in overlay if r["disposition"]=="PURGE_TOGETHER"})
    holds=dispositions["HOLD_LINK_UNRESOLVED"]
    comp=dispositions["KEEP_COMPOSITE"]
    check(all(r["validation_eligible"]=="NO" for r in overlay),"Unexpected roster admission")
    w=data["REPORT.md"]
    check(all(x in w for x in ("1 of 14 grid times","0 of 14 grid times","Operational Test Products","**No score.**")),
          "Missing gust admission findings")
    sim=list(csv.DictReader(StringIO(data["summary.csv"])))
    selected={r["domain"]:r for r in sim if r["n"]=="8" and r["subset"]=="all"}
    digits=lambda d: f"{float(selected[d]['residual_minus_direct_median']):+.3f}"
    wins=lambda d: selected[d]["delta_wins"]
    base,loss,routing=(digits(x) for x in ("nominal","loss_shift","routing_shift"))
    win_string="/".join(wins(x) for x in ("nominal","loss_shift","routing_shift"))
    cases=json.loads(data["example_receipt.json"])["regimes"]
    check({k:[x["stock_after"][0] for x in v] for k,v in cases.items()}==
          {"unaided":[3,2,2],"independent_ai":[1,1,0],"hybrid":[2,2,2]}, "Wrong scripted stock states")
    check(cases["unaided"][1]["primary"]==[0,1] and cases["unaided"][1]["feasible"] is True and
          cases["hybrid"][1]["feasible"] is False and cases["hybrid"][2]["primary"] is None, "Wrong zero/missing states")
    link=lambda name,label: f"[{label}]({links[name]})"
    marks={
        "## Chapter 4 Results": """### 3.16 Transfer and comparison gates

Episode adjudication is an outcome-blind metadata overlay. A conservative link prevents records from entering separate splits; a composite declaration cannot be split into separate obligations without source support. The gust comparison first checks forecast product status and valid-time support against the observation cadence. No score is created for incompatible support. In the conceptual runoff experiment, both estimators use the same invented rainfall and wetness. The low-fidelity simulation enters as a fixed offset on the log-one-plus peak scale; an intercept-only correction and the unadjusted simulator control for simpler uses of the same prior. The target generator uses parallel stores and conserves water. To test robustness without target fitting, hold paired synthetic inputs fixed while changing either the loss mechanism or routing, then compare on the same held storms. For the planned study, each scripted regime starts from the same stock in a separate rollout, and only feasible final shipments deplete its own inventory.

""",
        "## Chapter 5 Discussion and limitations": """### 4.16 Where candidate evidence did not transfer

The provisional April–June declaration roster contained related records and a composite storm window; none became an admitted monetary test case. Two authentic archived Guam forecasts likewise yielded no comparable score. In deliberately matched synthetic runoff, the physical offset helped when training was scarce; the same design lost under changed infiltration or routing. The tabletop replay distinguished feasible zero service, infeasible plans and absent outcomes while holding the scorer fixed. Table R1 reports the separate units and acceptance limits.

""",
        "## Chapter 6 Conclusion": """### 5.9 A useful prior is not a transportable result

Forecast availability and observation support are separate requirements: an exact archive key cannot establish either dissemination or that a sampled field represents an event maximum. Likewise, a conserved synthetic process can give a useful prior under one generating law and still increase error under a changed loss or routing law. A simpler physics calibration can outperform a more flexible correction even when the correction beats a direct baseline. These checks argue for independent, prespecified comparisons, not for extrapolating the simulated gain. Separate stock paths and a common scorer reduce software ambiguity, but do not remove the need for institutional clearance, an independently run comparator and a matched review opportunity in a prospective study.

""",
        "## References": """For the next evaluation, audit which declarations share one generating episode, reject physical products with incompatible time support, and include simple simulator controls alongside transfer models. The offline replay can verify the mechanics of independent stock trajectories; it cannot estimate a human–AI effect. None of these extensions changes the historical Track A benchmark or releases the FY2025 reservation.

"""
    }
    source=baseline.decode()
    for marker,addition in marks.items():
        token="\n"+marker+"\n"
        check(source.count(token)==1,"Ambiguous insertion: "+marker)
        source=source.replace(token,"\n"+addition+marker+"\n",1)
    appendix=f"""
## Appendix R Episode integrity, transfer sensitivity and scripted evaluation

**Table R1. Four checks on what may be scored or compared.** Their units differ and the rows are not pooled.

| Check | Reproduced result | Boundary | Evidence |
| --- | --- | --- | --- |
| FY2026 Q2 episode triage | {purged} records in {sets} new conservative purge sets; {holds} unresolved possible links; {comp} composite; 0/{n} eligible | Label-free and provisional; no mature obligations or independent test | {link("OVERLAY.json","Adjudication overlay")} |
| Guam archived gusts | 1/14 exact time matches for Mawar; 0/14 for Sinlaku; neither scored | Instantaneous test-status grids, not event-window maxima or authenticated public receipt | {link("REPORT.md","Archived product audit")} |
| Fictional runoff transfer | Median paired MAE delta {base}, {loss}, {routing}; wins {win_string} of 12 in nominal, loss-shift, routing-shift | Eight training simulations per seed; paired held storm profiles shared by domains; not field skill | {link("summary.csv","All support sizes and sensitivity results")} |
| Scripted tabletop replay | Final remaining stock: unaided 2, AI stand-in 0, hybrid 2; hybrid GREEN missing | Separate feasible zero, invalid shipment and no outcome; no participant or learned comparator | {link("example_receipt.json","Fictional three-regime replay")} |

At 128 training simulations per seed, the simple intercept-only physics correction had lower median error than the fitted residual model in the wet subset under both shifts. The chosen comparison therefore depends on both the comparator and the mechanism defining the held domain. The model comparison uses idealized complete rainfall for every method, not an archived forecast available at dispatch.

In the tabletop replay, the closed zone has positive need. An otherwise feasible shipment to the open zone can still produce zero minimum coverage without being invalid. A shipment into the closed zone is infeasible and does not deplete stock. An unsubmitted round has no score under the fixture. These are software properties, not estimates of any group's decisions.
"""
    out.write_text(source.rstrip()+"\n"+appendix,encoding="utf-8")

if __name__=="__main__":
    integrate(*(Path(x) for x in sys.argv[1:]))
