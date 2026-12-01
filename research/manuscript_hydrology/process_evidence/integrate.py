"""Build a separate, source-only revision with four pinned research receipts."""
import argparse
from decimal import Decimal,ROUND_HALF_UP
from hashlib import sha256
import json
from pathlib import Path
import re

PINS={
 "base":"ef0245be427bb93a28e3989027a099df415779f5139a2f0179c58db83dbca48c",
 "desmond":"158553c34fdc29540b46bb95d3098817246a89be31a321ffaa2fcb2c027e5bab",
 "transfer":"568e9a74b75df3aa27d9667f19b5cc66c4545a25c01143dc50b4c6c05cf66ebb",
 "constrained":"4d5eab1dfc98d75740c051ae9bfaf0b3c10fc6599314e5747f28eeafa7bbfef2",
 "salima":"04b52be8b6cb3621a41bf26e50ccc1c4ddab0ad0d966dcf747bdc72227dd276c"
}
ROOT="https://github.com/leonmarienga/ML-thesis/blob/"
D=ROOT+"2266ea9649b569eb254777deb1586a063c9fdb0b/research/followup_20261128/camels_desmond_diagnostic/"
S=ROOT+"4e905b176af0ee70b5a80dd7312d8478d8751d22/research/followup_20261128/malawi_salima_trigger/"
TR=ROOT+"0d2379f61c259564746295a8cacc77c998c8b1b1/research/synthetic/reservoir_transfer/"
CO=ROOT+"bddffe63ea8f88f1dafa83cbf24d04141c1dbb59/research/synthetic/reservoir_constrained/"
RQ=ROOT+"a3707968e2bd720dc1413bcab12b813608a7ddb9/research/followup_20261128/"
CK=ROOT+"1c5bbc5ac9ac198265776f8967c9fffc54f1580a/research/followup_20261128/rq5_assignment_inference/"

def pinned(key,f):
    data=f.read_bytes()
    if sha256(data).hexdigest()!=PINS[key]:
        raise ValueError(f"Pinned input differs: {key}")
    return data.decode()

def fmt(v,n=5):
    return f"{Decimal(str(v)).quantize(Decimal(1).scaleb(-n),rounding=ROUND_HALF_UP):.{n}f}"

def row(vals):
    return "| "+" | ".join(map(str,vals))+" |"

def update(paths):
    source=pinned("base",paths["base"])
    des,transfer,con,sal=[json.loads(pinned(k,paths[k])) for k in ("desmond","transfer","constrained","salima")]
    assert des["daily_method_rows"]==1080 and des["counts"]["desmond"]=={"eligible":5,"expected":5}
    assert con["verified_rows"]==400 and transfer["cells"]["nonlinear_4"]["adaptive_harmful"]==3
    assert sal["cash_achieved_later_update"]==0 and sal["cash_planned_households_later_update"]==1000
    assert sal["conflicting_trigger_dates"]==["2026-01-05","2026-01-07"] and not sal["raw_trigger_replayed"]
    m1=[]
    for k in ("2012","2013","2014","desmond"):
        r=des["counts"][k]; m=des["metrics_mm_h_excluding_peak_hour"][k]
        m1.append(row([k.title(),f"{r['eligible']}/{r['expected']}",
            *(fmt(m[j]["mae"]) for j in ("persistence","recession","cehgear","gradgb"))]))
    m2=[]
    for a,title in (("linear","Linear"),("saturating","Saturating"),("two_store","Two stores"),("unmetered","Unmetered inflow")):
        for b in ("nominal","shifted"):
            c=con["cells"][a+"_"+b]; m=c["methods"]
            m2.append(row([title,b,*(fmt(m[j]["mae"]) for j in (
                "ridge","projected_ridge","prior_ridge","constrained_linear","constrained_storage")),
                fmt(c["observable_budget_mae_lower_bound"])]))
    transforms=[
      ("## List of figures","- [Appendix M Rainfall response and early-action implementation evidence](#appendix-m-rainfall-response-and-early-action-implementation-evidence)"),
      ("## Chapter 1 Introduction","- **M1.** Observed-rainfall response reconstruction at Eden at Sheepmount\n- **M2.** Synthetic budget and mechanism mismatch"),
      ("## Chapter 3 Methodology","The CAMELS-GB v2 data paper specifies how catchment rainfall and averaged discharge share the ending-hour timestamp while retaining distinct physical meanings (Coxon et al., 2026). This enables a retrospective process test, but matching timestamps do not make future observed rainfall available at forecast issue. Documentary anticipatory-action evidence likewise should not collapse rule design, local selection and delivery into a single outcome. Appendix M develops these distinctions."),
      ("## Chapter 4 Results","### 3.11 Observed forcing, mechanism mismatch and implementation evidence\n\nA rainfall-response diagnostic at Eden at Sheepmount fixes winter training dates in 2007–10 and scores later archival dates without refitting. Forecast trajectories reset to the archived midnight discharge every day and use the subsequently observed rain; the estimand is reconstruction conditional on observed forcing. In a separate fictional experiment, the predictor's water budget and simulator mechanism are varied independently. Appendix M defines both designs. For anticipatory action, the framework preserves separate records for reported trigger eligibility, location choice, receipt time and activity execution."),
      ("## Chapter 5 Discussion and limitations","### 4.11 Conditional response gains and the gap between activation and delivery\n\nAt Sheepmount, the two observed-rain models lowered Desmond whole-trajectory error by 19.3% and 15.2% relative to dry recession, but missed the 5 December within-day peak magnitude by 1.284 and 1.405 mm/h. In the separate fictional study, constrained fits helped the saturating mechanism but lost in both two-store scenarios in all ten repetitions. The Salima operations report documents a separate implementation constraint: the selected district had a reported trigger, but no planned household cash transfers were completed. Appendix M traces these results."),
      ("## Chapter 6 Conclusion","### 5.4 What a physical constraint or trigger can establish\n\nA model can satisfy a conservation constraint with respect to its stated budget and still predict poorly if it omits a store or an inflow. Likewise, a reported trigger and district choice cannot certify that an implementing partner had enough time, registration, funds or stock to deliver a service. The three evidence types in Appendix M are complementary diagnostics, not a pooled validation. The prospective participant comparison still requires compatible second-look conditions and session-level assignment, not repeated packet observations counted as independent people."),
      ("## References","The new results clarify that observed inputs can strengthen a retrospective physical reconstruction without demonstrating an operational forecast, and an activation record can document a decision without establishing service delivery. They do not change the frozen historical benchmark or the FY2025 outcome reservation."),
      ("Federal Emergency Management Agency. (2024). *Mission Assignments* (FEMA Policy 104-010-3). https://www.fema.gov/sites/default/files/documents/fema_policy-104-010-3_mission-assignments_2024.pdf","Coxon, G., Zheng, Y., Barbedo, R., Cooper, H., Fileni, F., Fowler, H. J., Fry, M., Green, A., Gribbin, T., Harfoot, H., Lewis, E., Neto, G. G. R., Qiu, X., Salwey, S., & Wendt, D. E. (2026). CAMELS-GB v2: Hydrometeorological time series and landscape attributes for 671 catchments in Great Britain. *Earth System Science Data, 18*, 4345–4371. https://doi.org/10.5194/essd-18-4345-2026"),
      ("## Appendix B Allocation frontier","The new evidence in Appendix M has separate versioned scripts and numeric receipts. The existing executed archival notebook does not fit or verify the new rainfall-response model or reproduce the Salima documents. A clean build for the new version must keep these scopes explicit."),
      ("## Appendix D Implemented formulations",f"The [scripted offline decision trace]({RQ}rq5_decision_trace/README.md) separates the evidence cutoff, initial commitment, automated recommendation, override reason and selected dispatch. It provides no participant evidence or proof of blinding. The [assignment design check]({CK}REPORT.md) uses fictional complete records: a paired-session assignment test rejects 0 of 16 equally likely sharp-null assignments at 0.05, whereas treating replicated packet contrasts as independent rejects 4 of 16. This is a counterexample, not a power calculation or field error rate.")
    ]
    for old,new in transforms:
        marker="\n"+old+"\n"
        assert source.count(marker)==1,old
        source=source.replace(marker,"\n"+new+"\n\n"+marker[1:])
    old="Decision evidence revision, 1 December 2026 (manuscript source; not formal submission)"
    assert source.count(old)==1
    source=source.replace(old,"Process and implementation evidence revision, 1 December 2026 (manuscript source; not formal submission)")
    more=Path(__file__).with_name("APPENDIX_M.md").read_text().strip()
    for token,value in {"@M1@":"\n".join(m1),"@M2@":"\n".join(m2),"@DES@":D,
                        "@SAL@":S,"@TR@":TR,"@CO@":CO}.items():
        assert token in more
        more=more.replace(token,value)
    return source.rstrip()+"\n\n"+more+"\n"

def main():
    p=argparse.ArgumentParser()
    for k in PINS:
        p.add_argument(k,type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.output.resolve().parent!=a.base.resolve().parent or a.output.exists():
        raise ValueError("Build a new sibling file to preserve relative assets")
    a.output.write_bytes(update(vars(a)).encode("utf-8"))

if __name__=="__main__":
    main()
