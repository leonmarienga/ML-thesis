"""Change only the verified router and its two routed amount columns."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score,precision_recall_fscore_support,mean_absolute_error,
                             mean_squared_error,median_absolute_error,r2_score)
import baseline as b
import oof

LOCKED_FIXED="0fd8106f139351165b46216e74d3bbb1fb186f9029bf8575efb5008d1eeb3314"
VALID_PROB=1e-12

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    a=argparse.ArgumentParser(description=__doc__)
    for n in ["pins","gate","fixed","fixed_receipt","out"]:a.add_argument(n,type=Path)
    x=a.parse_args()
    gate=json.loads((x.gate/"receipt.json").read_text())
    b.require(gate["all_outer_passed"] and gate["inner_pairs_completed"]==18
              and gate["absolute_probability_tolerance"]==VALID_PROB,"Nested parity gate closed")
    for n,h in gate["outputs"].items():b.require(sha(x.gate/n)==h,"Gate receipt hash mismatch")
    b.require(sha(x.fixed)==LOCKED_FIXED,"Fixed candidate reference changed")
    chosen=json.loads((x.gate/"selection_receipts.json").read_text())
    env=oof.setup(x.pins)
    df=env["read_table"](x.pins/"cohort_features.csv")
    fixed=pd.read_csv(x.fixed)
    baseline=pd.read_csv(x.pins/"tail_point_predictions.csv").query("variant=='forward_hurdle_and_band_specialists'").set_index("disasterNumber",verify_integrity=True)
    b.require(b.identity(x.pins/"tail_point_predictions.csv")==b.PIN["tail_point_predictions.csv"],"Baseline archive pin")
    receipt=json.loads(x.fixed_receipt.read_text())
    columns=[f"p{i}" for i in range(6)]
    changed=[]; diffs=[]; n_flip=0; support={}
    for year in env["YEARS"]:
        tr,te=env["split"](df,year)
        k=str(year)
        support[k]={}
        pairs=[("held",year,tr,te,chosen["outer"][k]["pick"])]
        for inner in range(year-3,year):
            ti,vi=env["split"](tr,inner)
            r=chosen["inner"][k][str(inner)]
            b.require(oof.index_rows(ti,vi)==r["partition"],"Nested roster changed")
            pairs.append(("inner_oof",inner,ti,vi,r["decision"]["pick"]))
        for label,inner,t,v,p in pairs:
            u=fixed.query("outer_fy==@year and role==@label and fyDeclared==@inner").set_index("disasterNumber",verify_integrity=True)
            part=u.loc[v.disasterNumber].reset_index()
            part=part[fixed.columns].copy()
            b.require(np.allclose(part.target,v.target) and np.array_equal(part.actual_band,v.actual_band),"Rejoin labels")
            def direct(test):
                p1,_=env["fit_predict"](t,oof.masked(test),env["META"],p["family"],p["hp"])
                amounts,med,_=env["specialist_amounts"](t,oof.masked(test),env["META"])
                return p1,amounts,med
            pp,e,m=direct(v); who=np.arange(len(v)); old=part.predicted_band.to_numpy(); new=pp.argmax(1)
            b.require(np.max(abs(e[who,old]-part.specialist.to_numpy()))<=.01 and
                      np.max(abs(m[who,old]-part.band_median.to_numpy()))<=.01,
                      "Non-routing candidate recipe failed same-route parity")
            if label=="held":
                flipped=v.copy()
                flipped["target"]=np.where(v.actual_band.eq(5),0,7e8);flipped["actual_band"]=np.where(v.actual_band.eq(5),0,5)
                b.require(all(np.array_equal(z,q) for z,q in zip((pp,e,m),direct(flipped))),"Held target mutated predictor")
                n_flip+=len(v)
                diff=float(np.max(abs(e[who,new]-baseline.loc[v.disasterNumber,"amount_usd"].to_numpy())))
                b.require(diff<=.01,"Original specialist outer amount did not match archive")
                diffs.append(diff)
            part[columns]=pp
            part["predicted_band"]=new
            part["specialist"]=e[who,new]
            part["band_median"]=m[who,new]
            changed.append(part)
            support[k][str(inner)]={"role":label,"rows":len(v),"changed_route":int(np.sum(old!=new))}
    full=pd.concat(changed,ignore_index=True);b.require(len(full)==len(fixed)==1286 and n_flip==376,"Cohort size mismatch")
    x.out.mkdir()
    f=x.out/"candidate_rows.csv";full.to_csv(f,index=False,float_format="%.16g")
    receipt["outputs"]={"candidate_rows.csv":sha(f)}
    receipt.update(scope="Verified nested routing comparator; no controller score",router="Archived nested metadata router",
                   exact_held_label_mutation_cases=n_flip,nested_support=support,
                   max_original_specialist_absolute_difference_usd=max(diffs),fixed_ledger_sha256=LOCKED_FIXED,
                   preserved_original_global_amount_candidates=True)
    (x.out/"oof_receipt.json").write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":main()
