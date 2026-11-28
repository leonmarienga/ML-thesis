"""Apply the immutable predecessor scoring implementation to the new report panel."""
import csv
import datetime as dt
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

PILOT_SHA="36f50bc3b1c2cfa80b0b23391f8fb363d888fd2cbef3ed9fd2e6c2c9bdd38fbc"
SEASONS=(2022,2024)

def run(pilot_path, obs, result):
    if sha256(pilot_path.read_bytes()).hexdigest()!=PILOT_SHA:
        raise ValueError("immutable pilot code does not match")
    spec=importlib.util.spec_from_file_location("pinned_pilot",pilot_path)
    pilot=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pilot)
    pilot.SEASONS=SEASONS
    data={}
    with obs.open(newline="") as f:
        for a in csv.DictReader(f):
            d=dt.date.fromisoformat(a["report_date"])
            key=d,a["gacc"]
            if key in data or d.year not in SEASONS or a["gacc"] not in pilot.GACCS or int(a["personnel"])<0:
                raise ValueError("invalid observation")
            data[key]=int(a["personnel"])
    if not data:
        raise ValueError("no observations")
    keys, groups, overall=pilot.evaluate(data)
    if any(g["n_scored"]==0 for g in groups):
        raise ValueError("unadjudicated: at least one region completely unobserved")
    result.mkdir(exist_ok=True)
    for name,rows in (("case-errors.csv",keys),("season-gacc.csv",groups)):
        with (result/name).open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
            w.writeheader();w.writerows(rows)
    (result/"result.json").write_text(json.dumps(overall,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
