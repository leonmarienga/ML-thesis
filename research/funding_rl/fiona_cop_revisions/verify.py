"""Reconcile two public table vintages without assigning signed target values."""
from datetime import datetime,date
from pathlib import Path
from copy import deepcopy
import json

def require(x,message):
    if not x:
        raise ValueError(message)

def compute(doc):
    require(doc["scope"]=="4671-DR-PR" and len(doc["editions"])==2,"scope")
    dec=date.fromisoformat(doc["declaration_date"])
    a,b=doc["editions"]
    def skim(e):
        snap=datetime.fromisoformat(e["snapshot"])
        cov=datetime.fromisoformat(e["presentation"])
        require(snap<cov and e["first_public_receipt"] is None,"source clocks")
        keyed={tuple(r[:4]): tuple(r[4:]) for r in e["rows"]}
        require(len(keyed)==len(e["rows"])==5,"distinct displayed keys")
        require(all(type(n) is int and n>=0 for _,n in keyed.values()),"amount units")
        return snap, keyed
    sa, x=skim(a)
    sb, y=skim(b)
    require(sa<sb and x.keys()==y.keys(),"cross-edition displayed keys")
    changes={":".join(k):y[k][1]-x[k][1] for k in sorted(x)}
    sa1,sb1=a["summary"],b["summary"]
    delta=sb1["obligated"]-sa1["obligated"]
    residual=delta-sum(changes.values())
    e0,e1=(sum(r[5] for r in e["rows"]) for e in (a,b))
    require(residual==(sb1["obligated"]-e1)-(sa1["obligated"]-e0),"arithmetic remainder")
    def band(v):
        return 1+sum(v>=t for t in [100000,1000000,50000000,200000000,500000000])
    return dict(elapsed_days=[(s.date()-dec).days for s in [sa,sb]],vintage_separation_days=(sb.date()-sa.date()).days,
        open_sum_usd=[e0,e1],expenditure_difference_usd=sb1["expended"]-sa1["expended"],
        obligation_difference_usd=delta,displayed_row_changes_usd=changes,
        displayed_open_sum_difference_usd=e1-e0,unreconciled_summary_change_usd=residual,
        descriptive_vintage_bands=[band(s["obligated"]) for s in (sa1,sb1)],
        ending_date_changes=sum(x[k][0]!=y[k][0] for k in x),
        unchanged_counts=[sa1["original"]==sb1["original"],sa1["agencies"]==sb1["agencies"]],
        pre_declaration_displayed_start_count=sum(date.fromisoformat(k[3])<dec for k in x),
        decision_time_feature_admitted=False,signed_maturity_target_admitted=False)

def main():
    d=json.loads(Path(__file__).with_name("source.json").read_bytes())
    result=compute(d)
    mutations=[lambda t:t.update(scope="3583-EM-PR"),
               lambda t:t["editions"][0].update(first_public_receipt=t["editions"][0]["presentation"]),
               lambda t:t["editions"][0]["rows"].append(t["editions"][0]["rows"][0]),
               lambda t:t["editions"][1]["rows"][0].__setitem__(1,"OTHER")]
    for mutation in mutations:
        t=deepcopy(d);mutation(t)
        try:
            compute(t)
        except ValueError:
            continue
        raise RuntimeError("unrejected mutation")
    print(json.dumps({**result,"negative_tests":len(mutations)},sort_keys=True,indent=2))

if __name__=="__main__":
    main()
