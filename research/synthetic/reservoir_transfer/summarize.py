"""Aggregate archived episode metrics: equal weight across repeated independent seeds."""
from collections import defaultdict
import csv
import json
from statistics import mean
from pathlib import Path

def run(path):
    metrics=("mae","peak_error","peak_step_error","budget_excess","negative_fraction")
    by=defaultdict(lambda: defaultdict(list))
    switches={}
    cells={}
    with path.open() as f:
        for row in csv.DictReader(f):
            key=row["regime"],int(row["train_episodes"]),int(row["repeat"]),row["model"]
            q=by[key]
            assert int(row["event"])==len(q["mae"])
            for metric in metrics:
                q[metric].append(float(row[metric]))
            if row["model"]=="adaptive":
                v=int(row["adaptive_transfer"])
                assert switches.setdefault(key[:-1],v)==v
    assert len(by)==192 and all(len(v["mae"])==64 for v in by.values())
    for regime,n,_,_ in sorted(by):
        label=f"{regime}_{n}"
        if label in cells:
            continue
        methods=("target_only","source_only","fixed_transfer","adaptive")
        values={m:{met:[mean(by[regime,n,r,m][met]) for r in range(8)] for met in metrics} for m in methods}
        delta=[a-b for a,b in zip(values["fixed_transfer"]["mae"],values["target_only"]["mae"])]
        chosen=[switches[regime,n,r] for r in range(8)]
        cells[label]=dict(models={m:{k:round(mean(v),10) for k,v in v.items()} for m,v in values.items()},
                          fixed_delta_range=[round(min(delta),10),round(max(delta),10)],
                          fixed_harmful=sum(x>0 for x in delta),adaptive_uses_transfer=sum(chosen),
                          adaptive_harmful=sum(x>0 and c for x,c in zip(delta,chosen)))
    return {"episodes_per_seed_and_cell":64,"repetitions":8,"cells":cells}

if __name__=="__main__":
    print(json.dumps(run(Path("ledger.csv")),indent=2,sort_keys=True))
