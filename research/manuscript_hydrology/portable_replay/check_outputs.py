"""Independently recompute selected receipt outputs directly from the locked bundled evidence."""
import argparse
from collections import defaultdict
import csv
from decimal import Decimal,ROUND_HALF_UP
from fractions import Fraction
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
from statistics import mean,median
from zipfile import ZipFile

OUTER_SHA="0b1093a320e09a95c6683edee856c4ec2518e7773a909cce9fa5c92e0c65e10d"

def require(ok, message):
    if not ok: raise ValueError(message)

def sha(data): return sha256(data).hexdigest()
def reader(z,n):
    data=z.read(n)
    if n.endswith(".gz"): data=gzip.decompress(data)
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
def j(z,n): return json.loads(z.read(n))
def stdout(z,n,cell):
    c=next(c for c in j(z,n)["cells"] if c.get("id")==cell)
    out=c["outputs"]
    require(len(out)==1 and out[0]["output_type"]=="stream" and out[0]["name"]=="stdout","Unknown archived output type")
    t = out[0]["text"]
    return "".join(t) if isinstance(t,list) else t
def currency(v, d): return f"{v.quantize(Decimal(d),rounding=ROUND_HALF_UP):f}"
def implied(s,*lines):
    return all(line in s for line in lines)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    p.add_argument("replay_receipt",type=Path)
    a=p.parse_args()
    blob=a.archive.read_bytes()
    require(sha(blob)==OUTER_SHA,"Archive digest changed")
    r=json.loads(a.replay_receipt.read_bytes())
    require(r["archive_sha256"]==OUTER_SHA and all(t["status"]=="passed" and t["stdout_text_exact"] is True
            for t in r["notebooks"].values()),"Need an accepted portable runtime receipt")
    findings={}
    with ZipFile(io.BytesIO(blob)) as z, ZipFile(io.BytesIO(z.read("Appendix_L_Replay.zip"))) as l:
        ar="notebook/Thesis_Archive_Reproduction.executed.ipynb"
        app_l="Appendix_L_Replay.executed.ipynb"
        app_m="process-replay/Appendix_M_Replay.executed.ipynb"
        for notebook,n,where in (("thesis_archive",ar,z),("appendix_l",app_l,l),("appendix_m",app_m,z)):
            require(sha(where.read(n))==r["notebooks"][notebook]["reference_sha256"],"Receipt did not use this exact notebook archive")
        base="evidence/research/"
        funding=reader(z,base+"funding_rl/predictions.csv")
        require(all(2019<=int(x["fyDeclared"])<=2024 for x in funding),"Only archived historical cutoffs may be scored")
        group=defaultdict(list)
        for x in funding: group[x["variant"]].append(x)
        require(len(funding)==1880 and len(group)==5 and all(len(g)==376 for g in group.values()),"Funding prediction cardinality changed")
        f={}
        for name,rows in group.items():
            f[name]=currency(mean(abs(Decimal(row["target"])-Decimal(row["amount_usd"])) for row in rows),"0.01")
        fm=j(z,base+"funding_rl/baseline_metrics.json")["metrics"]
        require(all(m==currency(Decimal(str(fm[name]["all"]["all"]["mae"])),"0.01") for name,m in f.items()),
                "Archived funding MAE did not reconcile to the cent")
        q=j(z,base+"streamflow_vintage/cnrfc_napa_cohort/verified-samples.json")["case_hours"]
        napa=defaultdict(list)
        for row in q:
            obs=Decimal(row["observed_cfs"]); det=Decimal(row["deterministic_cfs"])
            ens=sorted(map(Decimal,row["ensemble_cfs"])); med=median(ens); n=len(ens)
            def qtile(p):
                index=p*(n-1); low=int(index)
                return ens[low]+(index-low)*(ens[low+1]-ens[low])
            napa[row["cycle"]].append((abs(det-obs),abs(med-obs),qtile(Decimal(".1"))<=obs<=qtile(Decimal(".9"))))
        require(len(napa)==3 and all(len(v)==2 for v in napa.values()),"Napa sample support changed")
        def metrics(keys):
            arrays=[row for k in keys for row in napa[k]]
            return [currency(mean(v),"0.01") for v in zip(*[row[:2] for row in arrays])]+[sum(row[2] for row in arrays)]
        all_mae=metrics(napa); recent=metrics(sorted(napa)[1:])
        require(all_mae==["539.33","859.00",5] and recent==["241.73","325.12",4] and
                implied(stdout(z,ar,"napa-check"),"539.33 / 859.00","241.73 / 325.12"),"Napa receipt mismatch")
        grid=reader(z,base+"notice_vintage_grid/ledger.csv.gz")
        errors={}
        for rule in ("plan_binary","plan_class","report_class","fresh_report_class"):
            errors[rule]=[sum(x["oracle"]=="0" and x[rule]=="1" for x in grid),sum(x["oracle"]=="1" and x[rule]=="0" for x in grid)]
            z1,z2=errors[rule]
            require(f"{rule}: {z1} false dispatches; {z2} missed eligible slots." in stdout(z,ar,"roads-check"),"Road receipt mismatch")
        require(len(grid)==576 and len({x["world"] for x in grid})==72,"Road grid support changed")
        findings["archive"]={"funding_model_mae_usd":f,"funding_prediction_rows":len(funding),
                             "napa_case_hours":len(q),"napa_mae_cfs_and_covered":all_mae,"road_grid_slots":len(grid),"road_grid_errors":errors}
        votes=j(l,"evidence/florence/receipt.json")["cutoffs"]
        require(len(votes)==6 and all(x["verified_receipt"] is None for x in votes),"Florence clock scope changed")
        discrepancy={k:sum(x[k]!=x["issue_label"] for x in votes) for k in ("physical","wmo")}
        require(discrepancy=={"physical":3,"wmo":2} and "physical 3; WMO 2" in stdout(l,app_l,"clock-gate"),"Florence receipt mismatch")
        dp=j(l,"evidence/allocation/dp-receipt.json")["large"]
        c=dp["case"]; q=dp["result"]["submission"]["shipments"]
        require(all(a==10000 for row in c["arrival_bp"] for a in row) and all(v==1 for k in ("cargo","volume","weight") for v in c[k]),"DP unit case changed")
        delivered=sum(map(sum,q))
        min_zone=min(Fraction(sum(col),sum(need)) for col,need in zip(zip(*q),zip(*c["need"])))
        require(all(sum(row)<=s for row,s in zip(q,c["stock"])) and all(sum(col)<=cap for col,cap in zip(zip(*q),c["route"]))
                and delivered<=c["handling"] and delivered==sum(c["stock"])==42 and min_zone==Fraction(5,12),"Exact large-case receipt mismatch")
        require(min_zone==Fraction((sum(c["stock"])//len(c["route"])),sum(row[0] for row in c["need"])),"Stock bound did not certify min score")
        ledger=reader(l,"evidence/allocation/arrival-ledger.csv")
        policies=defaultdict(list)
        for row in ledger:
            p=Fraction(row["forecast_p"]); a,b=map(Fraction,[row["world_1"],row["world_2"]])
            v,w=map(Fraction,[row["world_1_delivered"],row["world_2_delivered"]])
            policies[row["policy"]].append((a*p+b*(1-p),min(a,b),v*p+w*(1-p)))
        for policy,rows in policies.items():
            require(len(rows)==24 and (" ".join([policy,*map(str,map(mean,zip(*rows)))]) in stdout(l,app_l,"arrival-objectives")),
                    "Arrival world output did not reconcile")
        require(len(ledger)==144 and len(policies)==6,"Arrival ledger coverage changed")
        findings["appendix_l"]={"florence_cutoffs":len(votes),"florence_clock_disagreements":discrepancy,
                                "exact_dp_large_floor":str(min_zone),"weighted_delivered":delivered,
                                "fictional_world_scores":2*len(ledger),"arrival_objectives_reaggregated":len(policies)}
        prefix="process-replay/evidence/"
        ds=reader(z,prefix+"desmond/scores.csv.gz")
        dm={k:currency(mean(Decimal(x["mae"]) for x in ds if x["group"]=="desmond" and x["model"]==k),"0.00001")
            for k in ("recession","cehgear","gradgb")}
        require(dm=={"recession":"0.38512","cehgear":"0.31071","gradgb":"0.32667"} and len(ds)==1080 and
                implied(stdout(z,app_m,"m-desmond"),*dm.values(),"1,080 rows"),"Desmond row result mismatch")
        bags=[reader(z,prefix+f"transfer/ledger_{k}.csv.gz") for k in ("matched_linear","nonlinear","slow_linear")]
        transfer=sum(map(len,bags)); repeats=len(reader(z,prefix+"constraint/repeats.csv"))
        require(transfer==12288 and repeats==400 and implied(stdout(z,app_m,"m-fictional"),"12,288","400"),"Fictional scope mismatch")
        s=j(z,prefix+"salima/evidence.json")
        late=s["later_update"]; receipt=j(z,prefix+"salima/receipt.json")
        spend_categories=sum(map(Decimal,late["category_expenditures_chf"]))
        spend_gap=Decimal(late["reported_spent_chf"])-spend_categories
        require(late["cash_household_target"]==1000 and late["cash_achieved"]==0 and
                spend_categories==Decimal(receipt["visible_categories_subtotal_chf"]) and
                spend_gap==Decimal(receipt["narrative_spend_minus_visible_categories_chf"]) and
                receipt["raw_trigger_replayed"] is False and implied(stdout(z,app_m,"m-salima"),"1,000 targeted","zero cash"),
                "Salima documentary arithmetic changed")
        findings["appendix_m"]={"desmond_row_metrics":len(ds),"desmond_trajectory_mae_mm_h":dm,
                                "fictional_transfer_rows":transfer,"fictional_constraint_rows":repeats,
                                "salima_target_households":late["cash_household_target"],"salima_achieved_per_update":late["cash_achieved"],
                                "salima_spend_gap_chf":str(spend_gap)}
    print(json.dumps({"archive_sha256":OUTER_SHA,"recomputation":"stdlib only, checked against accepted replay and archive output",
                      "results":findings},sort_keys=True,indent=2))
if __name__=="__main__": main()
