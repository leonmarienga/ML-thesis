"""Build the source-only RQ4 Appendix G from frozen verified result summaries."""
import csv
from decimal import Decimal
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import sys

REF="8b2028f3e5f1d68b4920405430fe4bfe89349edd"
URL=f"https://github.com/leonmarienga/ML-thesis/blob/{REF}/research/followup_20261128/rq4_arrival_yield"
PINS={
 "evidence/regime_summary.csv":"30cd64a7e57b4de1feffb47df7ce6683186560b185f5bdaaed53e6886ead77b9",
 "evidence/rankings.csv":"e6e58827890951822f90a0e61403a1f18e928e13501fef2e5a468c3f9a8c784a",
 "evidence/summary.json":"344f82e1c7811aaeb750b2c2f90b35661c567250898d0d090bb9c87c94de90ce",
 "case_rankings_exploratory.csv":"89b9fbb50230b5d971a32d7408f7a02edd6f0727da4249070c1c36ff6f2bd380"}
def load(src,n):
    b=(src/n).read_bytes()
    if sha256(b).hexdigest()!=PINS[n]:
        raise ValueError(f"bad evidence hash: {n}")
    return b.decode()
def fmt(s): return f"{Decimal(s)*100:.2f}%"
def fmtpp(s): return f"{Decimal(s):.2f}"

def main(src,out):
    a,b,c,d=[load(src,n) for n in PINS]
    read=lambda s:list(csv.DictReader(StringIO(s)))
    rows=read(a); ranks=read(b); checks=json.loads(c)["checks"]; changes=read(d)
    if len(rows)!=36 or len(ranks)!=36 or len(changes)!=24 or checks["worlds"]!=48 or checks["policies"]!=3:
        raise ValueError("unexpected experiment design")
    if not checks["all_144_archive_case_policy_baselines_match"] or not all(x["ranking_changed"]=="False" for x in ranks):
        raise ValueError("report claims no longer match")
    pooled={(r["policy"],r["shock_fraction"]):r for r in rows if r["regime"]=="all"}
    table=["| 0% floor policy | Baseline least-zone | 10% yield loss | 25% yield loss | 25% change (pp), with descriptive interval |",
           "| --- | ---: | ---: | ---: | ---: |"]
    for k,h in [("efficiency","Efficiency"),("vulnerability","Vulnerability priority"),("maxmin","Max-min")]:
        z,lo,hi=(pooled[k,p] for p in ("0","0.1","0.25"))
        table.append(f"| {h} | {fmt(z['least_served'])} | {fmt(lo['least_served'])} | {fmt(hi['least_served'])} | {fmtpp(hi['least_served_delta_pp'])} [{fmtpp(hi['least_delta_lower_95_pp'])}, {fmtpp(hi['least_delta_upper_95_pp'])}] |")
    rev={r["metric"]:int(r["worlds_with_pairwise_strict_reversal"]) for r in changes if r["regime"]=="all" and r["shock_fraction"]=="0.25"}
    regime={r["regime"]:r for r in rows if r["policy"]=="maxmin" and r["shock_fraction"]=="0.25"}
    shock=pooled["maxmin","0.25"]
    text=f"""## Appendix G Conditional service loss after dispatch

### G.1 Purpose and design

This follow-up asks whether a fair allocation on paper remains fair when shipments to higher-vulnerability zones are less likely to arrive within the service horizon. It differs from Appendix F, where the dispatcher sees incomplete requests. Here all demand denominators, forecasts, stocks, route capacities and precommitted decisions stay fixed. The [archived implementation and replay]({URL}/REPORT.md) reconstruct two dispatch stages for three zero-floor policies in the same 48 synthetic worlds, with parity against 144 archived world-policy summaries. The evaluation multiplies the baseline arrival fractions for all five commodities in the three highest-vulnerability zones by 0.90 or 0.75. It does not reroute or reoptimize. Delayed units are unserved within the modeled horizon, not necessarily permanently lost.

### G.2 Results

**Table T17.** Mean least-served-zone coverage across 48 matched synthetic worlds. The 95% intervals summarize the paired, within-stratum world bootstrap, not uncertainty about real deliveries. Shock levels are relative changes in arrival yield; the final column reports percentage points.

{chr(10).join(table)}

At the 25% loss setting the identity of the least-served zone set changed in {shock["least_zone_set_switches"]}/48 max-min worlds. The absolute decrease was {abs(Decimal(regime["normal"]["least_served_delta_pp"])):.2f} points in normal worlds, {abs(Decimal(regime["delay"]["least_served_delta_pp"])):.2f} in delay worlds, and {abs(Decimal(regime["closure"]["least_served_delta_pp"])):.2f} in closure worlds. On average the three policies retained their order for total, high-vulnerability and least-zone coverage, both pooled and within each transport regime. A separate exploratory within-world comparison found strict pairwise reversals in {rev["overall"]}/48 worlds for total coverage and {rev["least_served"]}/48 worlds for least-zone coverage, despite the unchanged rankings of means. This is not additional independent replication.

### G.3 Interpretation and limits

Uniform proportional loss in the selected zones necessarily scales that subgroup's aggregate coverage by the same factor. The new diagnostic is how the minimum and its location change across otherwise fixed plans. A small fall in closure worlds does not demonstrate resilience, because already-low or zero service leaves little to lose. Without time-stamped arrival data, neither the magnitude of the shock nor its concentration is established for a real relief system. The experiment estimates no adaptive benefit, need outside the simulator, or real effectiveness. This result does not change the historical funding benchmark or support a human-participant claim.
"""
    route="""# Optional edition integration notes

Append Appendix G after Appendix F in the optional allocation source edition. Add its heading to the contents and T17 to the list of tables. The fixed supervisor release is unchanged.

- **Methods, Chapter 3:** Separate incomplete demand observations (Appendix F) from a post-dispatch arrival loss (Appendix G). Both are conditional sensitivity tests, not observed disruption effects.
- **Results, Chapter 4:** The max-min mean least-zone share fell from 40.30% to 30.80% for the 25% modeled loss. Report that the average ranking did not change and identify within-world reversals as exploratory.
- **Discussion, Chapter 5:** Do not read a smaller loss under closures as proof of robustness; very low baseline coverage limits how much more can be lost.
- **Conclusion, Chapter 6:** Evaluation must separate chosen shipments from service delivered within the decision horizon. Adaptive policies and genuine time-stamped receipt evidence remain untested here.
"""
    out.mkdir(parents=True,exist_ok=False)
    files={"APPENDIX_G.md":text,"INTEGRATION.md":route}
    for name,body in files.items():
        (out/name).write_bytes(body.encode())
    receipt={"source_commit":REF,"inputs":PINS,"outputs":{n:sha256(t.encode()).hexdigest() for n,t in files.items()}}
    (out/"manifest.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
