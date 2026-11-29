"""Isolate roster, fixed-model, and tuning discrepancies in nested router replay."""
import argparse,json,platform
from pathlib import Path
import numpy as np
import pandas as pd
import scipy,sklearn
import baseline as b
import oof

PINS={"nested_hyperparameters.csv":"59dcfeaa80fd4d18cdcab0a2d0174e29df1f2020",
      "forward_training_roster.csv":"0595e599a5c790031ca845d50572da6951acdc8b",
      "forward_predictions.csv":b.PIN["forward_predictions.csv"]}

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("pins",type=Path);a.add_argument("gate",type=Path)
    x=a.parse_args();d=x.pins
    b.require(all(b.identity(d/p)==sha for p,sha in PINS.items()),"Input pin changed")
    b.guarded_years(d/"forward_predictions.csv")
    env=oof.setup(d)
    source=env["read_table"](d/"cohort_features.csv")
    archived=pd.read_csv(d/"forward_predictions.csv").query("variant=='nested_metadata'").set_index("disasterNumber")
    archived_train=pd.read_csv(d/"forward_training_roster.csv")
    grid=pd.read_csv(d/"nested_hyperparameters.csv").query("arm=='metadata'").copy()
    local=json.loads((x.gate/"selection_receipts.json").read_text())["outer"]
    out={}
    for y in env["YEARS"]:
        tr,te=env["split"](source,y)
        old=archived_train.query("test_year==@y").disasterNumber
        b.require(sorted(tr.disasterNumber)==sorted(old),f"Roster differs for {y}")
        g=grid.query("year==@y")
        chosen=g[g.selected_band_model].iloc[0]
        p,_=env["fit_predict"](tr,oof.masked(te),env["META"],chosen.family,int(chosen.parameter))
        actual=archived.loc[te.disasterNumber,[f"p_band_{k}" for k in range(6)]].to_numpy()
        error=float(np.max(abs(p-actual)))
        table=[]
        for r in local[str(y)]["grid"]:
            z=g[(g.family==r["family"]) & (g.parameter==r["hp"])]
            b.require(len(z)==1,"Grid row mismatch")
            row=z.iloc[0]
            table.append(dict(family=r["family"],param=r["hp"],archived_inner_f1=float(row.inner_macro_f1),
                              local_inner_f1=r["macro_f1"]))
        out[str(y)]={"training_roster_exact":True,"n_train":len(old),"n_test":len(te),
          "archive_choice":{"family":chosen.family,"hp":int(chosen.parameter)},
          "local_choice":local[str(y)]["pick"],"fixed_archive_choice_max_delta":error,
          "fixed_archive_choice_route_disagreements":int(np.sum(p.argmax(1)!=actual.argmax(1))),"grid":table}
    print(json.dumps({"scope":"Diagnostics only; do not use archived held labels for selection",
      "environment":{"python":platform.python_version(),"sklearn":sklearn.__version__,"pandas":pd.__version__,
        "numpy":np.__version__,"scipy":scipy.__version__},"years":out,"pins":PINS},indent=2,sort_keys=True))

if __name__=="__main__":main()
