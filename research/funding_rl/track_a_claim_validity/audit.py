"""Read-only reconciliation of exact published pre-2025 prediction ledgers."""
from collections import Counter,defaultdict
import csv
from decimal import Decimal as D
from hashlib import sha256
import json
from pathlib import Path
import sys

p=Path(sys.argv[1])
pin={"all_912_immutable_overlay.csv":"68f99ac7fcef653843b2c5b5066b740d480878b8bbf099463f6225f2171ff2b0",
"decision_time_matched_predictions.csv":"3b7ee6f75424a06ec0ecf061a4616e60cc941466066ac6499322975536dbce1a",
"decision_time_metrics.csv":"dc1ece2ee213fece90f376407f8eff22b7b4368c509fadd2564cd94e14c70799"}
def rows(name):
    raw=(p/name).read_bytes()
    if sha256(raw).hexdigest()!=pin[name]:raise ValueError("Unexpected source bytes: "+name)
    return list(csv.DictReader(raw.decode().splitlines()))
allrows=rows("all_912_immutable_overlay.csv")
frozen={r["disasterNumber"]:r for r in allrows}
assert len(allrows)==len(frozen)==912
assert {int(r["fyDeclared"]) for r in allrows}==set(range(2010,2025))
by=defaultdict(dict)
for r in rows("decision_time_matched_predictions.csv"):
    key=r["disasterNumber"]
    assert key not in by[r["variant"]] and 2019<=int(r["fyDeclared"])<=2024
    by[r["variant"]][key]=r
base="fixed_metadata_purged_forward"
keys=set(by[base])
assert len(by)==8 and len(keys)==376 and keys<=frozen.keys()
bands=["0-100K","100K-1M","1M-50M","50-200M","200-500M","500M+"]
metrics={(r["variant"],r["scope"]):r for r in rows("decision_time_metrics.csv")}
actual={k:int(by[base][k]["actual_band"]) for k in keys}
episode={k:by[base][k]["event_group"] for k in keys}
tail={k for k,v in actual.items() if v>=3}
assert len(tail)==13
for k in keys:
    assert frozen[k]["actual_band"]==bands[actual[k]]
    assert abs(D(frozen[k]["target"])-D(by[base][k]["target"]))<D(".00001")
def argmax(r):
    probs=[D(r[f"p_{i}"]) for i in range(6)]
    return max(range(6),key=probs.__getitem__)
pred={model:{k:argmax(r) for k,r in cases.items()} for model,cases in by.items()}
pred["archived_track_A_descriptive"]={k:bands.index(frozen[k]["router_pred"]) for k in keys}
def calc(choices,keys,truth):
    c=Counter((truth[k],choices[k]) for k in keys)
    hits=sum(c[i,i] for i in range(6))
    macro=sum(D(2*c[i,i])/max(1,sum(c[i,j]+c[j,i] for j in range(6))) for i in range(6))/6
    return hits,macro
out={}
for model, choices in pred.items():
    if model in by:
        case=by[model]
        assert set(case)==keys
        assert all((int(case[k]["actual_band"]),case[k]["event_group"],case[k]["fyDeclared"],D(case[k]["target"]))==(actual[k],episode[k],by[base][k]["fyDeclared"],D(by[base][k]["target"])) for k in keys)
        ma=sum(abs(D(case[k]["target"])-D(case[k]["amount_usd"])) for k in keys)/len(keys)
    else:
        ma=sum(abs(D(frozen[k]["target"])-D(frozen[k]["challenger_stack_prediction"])) for k in keys)/len(keys)
    n,f=calc(choices,keys,actual)
    archived=metrics[model,"same_forward_376"]
    assert abs(D(archived["accuracy"])-D(n)/376)<D("1e-12")
    assert abs(D(archived["macro_f1"])-f)<D("1e-12")
    assert abs(D(archived["mae_usd"])-ma)<D(".00001")
    fixed={k for k in keys if choices[k]==actual[k] and pred[base][k]!=actual[k]}
    lost={k for k in keys if choices[k]!=actual[k] and pred[base][k]==actual[k]}
    out[model]=dict(correct=n,percent=f"{D(n)/376*100:.2f}",macro_f1=f"{100*f:.2f}",mae_m=f"{ma/1000000:.3f}",
        fixes_vs_metadata=len(fixed),losses_vs_metadata=len(lost),
        episode_groups_with_changed_correctness=len({episode[k] for k in fixed|lost}),
        tail_identified=sum(choices[k]>=3 for k in tail),tail_alerts=sum(x>=3 for x in choices.values()))
all_hits=sum(r["actual_band"]==r["router_pred"] for r in allrows)
assert all_hits==830
print(json.dumps(dict(frozen_830_of_912=all_hits,matched_held=376,episode_groups=len(set(episode.values())),
    matched_tail=len(tail),lowest_band_baseline_correct=sum(v==0 for v in actual.values()),arms=out),indent=2,sort_keys=True))
