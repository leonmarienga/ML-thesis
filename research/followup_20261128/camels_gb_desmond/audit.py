"""Read only bounded station 76007 coverage and flags; never emit measured values."""
from collections import Counter
import csv
from datetime import datetime,timedelta
from hashlib import sha256
import json
import math
from pathlib import Path

SIZE=16198844
HASH="a518584f87fc44d2f0fba23237013ab5769bb69e196309ea6fc1628ac825a30a"
START=datetime(2015,12,4)
STOP=datetime(2015,12,9)
H=timedelta(hours=1)
HEADER=("date","precipitation_cehgear","precipitation_gradgb","discharge_spec",
        "discharge_vol","discharge_flag","level","level_flag")
NUMS=tuple(x for x in HEADER if x!="date" and not x.endswith("flag"))

def inspect(path):
    assert path.stat().st_size==SIZE, "station byte count"
    with path.open("rb") as f:
        assert sha256(f.read()).hexdigest()==HASH, "station byte identity"
    counts=Counter()
    flags={f:Counter() for f in ("discharge_flag","level_flag")}
    missing={"","na","nan","null"}
    expected=START
    total=0
    previous=None
    with path.open(newline="") as f:
        rows=csv.DictReader(f)
        assert tuple(rows.fieldnames)==HEADER
        for row in rows:
            t=datetime.fromisoformat(row["date"])
            assert t.tzinfo is None
            if previous is not None:
                assert t==previous+H
            previous=t
            total+=1
            if not START<=t<STOP:
                continue
            assert t==expected and None not in row
            expected+=H
            for k in NUMS:
                if row[k].strip().lower() in missing:
                    continue
                v=float(row[k]); assert math.isfinite(v)
                counts[k]+=1
                if v < 0:
                    counts[k+"_negative"]+=1
            for k in flags:
                val=row[k].strip().lower()
                if val not in missing:
                    val = str(int(float(val))) if float(val).is_integer() else val
                else:
                    val="missing"
                flags[k][val]+=1
    assert expected==STOP and previous==datetime(2022,10,1,8)
    assert total==280512
    return {"station_nrfa":"76007","station_sha256":HASH,"station_bytes":SIZE,
            "window_start_utc":"2015-12-04T00:00:00Z","window_end_exclusive_utc":"2015-12-09T00:00:00Z",
            "hourly_rows":int((STOP-START)/H),"station_timestamp_rows":total,
            "present_count":{k:counts[k] for k in NUMS},
            "negative_count":{k:counts[k+"_negative"] for k in NUMS},
            "flag_counts":flags,"numeric_measurements_emitted":0}
if __name__=="__main__":
    print(json.dumps(inspect(Path("station.csv")),sort_keys=True,indent=2))
