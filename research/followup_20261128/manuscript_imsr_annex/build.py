"""Build a strictly additive editorial variant from the previously published source."""
import argparse
import hashlib
import json
from pathlib import Path

REPO = "https://github.com/leonmarienga/ML-thesis"
FOLLOWUP = "research/followup_20261128"
BASE = "7edb63624f35e6181d813f2abba956d4bc024cb6"
INPUTS = {
    "base": (BASE, "research/submission_review/THESIS.md", "c405dae275515c71042dab6ba819f672183b275c5c88ebae630a7e760ad5e7ff"),
    "discovery": ("3b46f9d1514bb7c13776bc844bf7bb5c14c2d50b", FOLLOWUP+"/wildfire_imsr_personnel/result.json", "f9d4cdfe3a1d5f663c5570d814a89783173987f3d15fec9f371e71354a84b298"),
    "held": ("c48eb035ba31e79234f57a76d53d5765cf23b50c", FOLLOWUP+"/wildfire_imsr_validation/result.json", "5059f776d65a9b7a7a5d5eb92d9d427665bc5b53ea402aa1174d9ac48e8ff609"),
    "sensitivity": ("f381ddc33071aa26dbf253be09429fa088c7374a", FOLLOWUP+"/wildfire_imsr_page_sensitivity/result.json", "0ad98586c9c6bffe8f2bb583b7a64bf419188fd8ce49d9f4cbb098cfc6172718"),
}

def digest(b):
    return hashlib.sha256(b).hexdigest()

def read(k,path):
    data=path.read_bytes()
    if digest(data)!=INPUTS[k][2]:
        raise ValueError(f"{k} content hash mismatch")
    return data.decode("utf-8")

def link(k):
    c,p,_=INPUTS[k]
    return REPO+"/tree/"+c+"/"+str(Path(p).parent)

def evaluation(k,path):
    d=json.loads(read(k,path))
    seasons=tuple((y["season"],y["n_scored"]) for y in d["by_season"])
    expected={"discovery":((2020,920),(2021,790)),"held":((2022,550),(2024,920)),
              "sensitivity":((2022,710),(2024,920))}
    if seasons!=expected[k] or not d["passes_advance"] or d["n_planned"]!=1840:
        raise ValueError(f"{k} study identity mismatch")
    return d["by_season"]

def table(a,b,c):
    rows=["| Evidence set | Region-days / 920 | Persistence MAE | Damped trend MAE | MAE reduction |",
          "| --- | ---: | ---: | ---: | ---: |"]
    for scope,item in [("Discovery",x) for x in a]+[("Later seasons",x) for x in b]+[("Pagination sensitivity",c[0])]:
        rows.append(f"| {scope}, {item['season']} | {item['n_scored']} | {item['p0_mae_equal_gacc']:.2f} | {item['p1_mae_equal_gacc']:.2f} | {item['fractional_improvement']:.2%} |")
    return "\n".join(rows)

def update(base,a,b,c):
    methods="""An auxiliary staffing analysis used the National Interagency Coordination Center (NICC) Incident Management Situation Reports (IMSR). The endpoint was next calendar day's reported personnel assigned to active incidents for each of ten Geographic Area Coordination Centers, not unfilled requests, distribution outcomes or FEMA obligations. The discovery panel came from the date-labeled dataset of Nguyen et al. (2024); the separate, later-season comparison used exact official PDF links for 2022 and 2024. At each origin, persistence uses the previous count; the fixed challenger adds half of the difference between the previous two daily counts, floored at zero. Only three consecutive local report dates for the same region could contribute; missing rows were not set to zero. August through October was fixed in each year. The analysis averaged absolute errors equally across regions within each year and required a reduction of at least 5% in each season. The source manifest distinguishes nominal issue, observation and independently proven public availability. It does not certify the latter two for these personnel estimates.

"""
    results=f"""### Auxiliary wildfire staffing comparison

**Table T12.** Equal-region mean absolute error (MAE) for next day's *reported assigned personnel*. The pagination sensitivity uses the already examined 2022 season and is not a further independent test.

{table(a,b,c)}

The fixed trend crossed the 5% threshold on the matched historical days in both later seasons. It improved six of ten regions in 2022 and nine of ten in 2024; errors are not independent across days or regions. Of 188 planned report dates, 183 exact URLs resolved to PDFs. In 2022, 14 linked documents carried the required table on page 2 rather than page 1, five failed the national-versus-regional sum check, and five had no indexed link. The separate sensitivity admitted 12 of the 14 page-2 tables after both extraction methods agreed and left both remaining page-2 dates and the five sum discrepancies excluded. On its 160 newly paired cases in 2022, the trend was worse than persistence by 7.34 personnel MAE. The expanded 2022 reduction remained above 5% but was smaller than the original 9.11%; 2024 was unchanged. See the [discovery panel]({link('discovery')}), [later-season evidence]({link('held')}) and [pagination sensitivity]({link('sensitivity')}).

"""
    discussion="""The staffing comparison adds empirical evidence for a narrow, distinct administrative endpoint. It does not change the frozen historical funding benchmark, improve catastrophic-obligation calibration or validate the allocation optimizer. Uneven report availability limits the later-season comparison, and the 2022 pagination sensitivity shows that extraction rules materially affect the measured benefit. Before field use, evaluate the same forecasting rule in new seasons using verified issued versions and observation times. Unfilled orders, unmet need and actual delivery must be measured separately before an allocation policy can be evaluated.

"""
    ref="""Nguyen, D., Belval, E. J., Wei, Y., Short, K. C., & Calkin, D. E. (2024). Dataset of United States Incident Management Situation Reports from 2007 to 2021. *Scientific Data, 11*, Article 23. https://doi.org/10.1038/s41597-023-02876-8

"""
    replay=f"""The optional IMSR staffing supplement has a separate verification path. The [source ledgers and scoring code]({link('held')}) preserve dates, exact document hashes and the ten-region panel; a separate SQLite comparison reproduces both seasonal metrics. The [restricted pagination follow-up]({link('sensitivity')}) preserves the original panel and scores, releasing only the added verified observations and a separate result. Neither supplement reestimates funding, reads FY2025 outcomes, nor changes artifacts in the fixed supervisor-review package.

"""
    changes=[
        ("## Chapter 1 Introduction\n","- **T12.** Reported wildfire staffing: archival comparisons and pagination sensitivity\n\n"),
        ("![Figure F5. Separate paths for prototype review and selected-claim reproduction.]",methods),
        ("## Chapter 5 Discussion and limitations\n",results),
        ("## Chapter 6 Conclusion\n",discussion),
        ("Peherstorfer, B., Willcox",ref),
        ("**Table T11.** Scope of the",replay),
    ]
    text=base
    for marker,insert in changes:
        if text.count(marker)!=1 or insert in base:
            raise ValueError(f"ambiguous anchor: {marker}")
        text=text.replace(marker,insert+marker,1)
    check=text
    for _,insert in changes:
        if check.count(insert)!=1:
            raise ValueError("nonunique editorial delta")
        check=check.replace(insert,"",1)
    if check!=base:
        raise ValueError("base contains modifications outside six additions")
    return text

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    for k in INPUTS:
        cli.add_argument(k,type=Path)
    cli.add_argument("out",type=Path)
    t=cli.parse_args()
    if t.out.exists():
        cli.error("refuse to overwrite; choose a fresh editorial directory")
    base=read("base",t.base)
    results=[evaluation(k,getattr(t,k)) for k in ("discovery","held","sensitivity")]
    built=update(base,*results).encode("utf-8")
    t.out.mkdir(parents=True)
    (t.out/"THESIS_FOLLOWUP.md").write_bytes(built)
    (t.out/"manifest.json").write_text(json.dumps({
        "scope":"Editor source variant only; no changes to delivered package or formatted Word/PDF.",
        "base_retained_by_exact_reverse_check":True,"editorial_insertions":6,
        "manuscript_sha256":digest(built),
        "inputs":{k:{"commit":c,"path":p,"sha256":h,"url":REPO+"/blob/"+c+"/"+p} for k,(c,p,h) in INPUTS.items()}
    },sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    main()
