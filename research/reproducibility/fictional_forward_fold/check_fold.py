"""Synthetic-only regression for the immutable training functions."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("analysis", type=Path)
args = parser.parse_args()
for file, oid in {
    "thesis_forward_models.py": "f9e4a4a4359853b10960f28a74e0af9e258e468d",
    "thesis_hazard_features.py": "c9f8e7a3f81c7c5c6b8b92d569f346206c91e7b3",
}.items():
    data = (args.analysis / file).read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == oid
sys.path.insert(0, str(args.analysis.resolve()))
import numpy as np
import pandas as pd
import thesis_forward_models as model

AMOUNTS = [25_000, 150_000, 4_000_000, 90_000_000, 300_000_000, 700_000_000]
rows = []
fields = sorted({c for fields in model.ARMS.values() for c in fields})
for fy, count in [(2015, 96), (2016, 18), (2017, 18), (2018, 18), (2019, 12)]:
    for i in range(count):
        start = pd.Timestamp(f"{fy}-02-01") + pd.Timedelta(days=i % 16)
        row = {k: None if (i+j)%5==0 else float((i*17+j*7+fy)%53)
               for j,k in enumerate(fields)}
        row.update({c: (i+j)%2 for j,c in enumerate(model.META[2:])})
        row.update(disasterNumber=f"fictional-{fy}-{i:03d}", fyDeclared=fy, start=start,
                   end=start+pd.Timedelta(days=4), declaration=start+pd.Timedelta(days=1),
                   event_group=f"episode-{fy}-{i}", incidentType="Fictional Flood",
                   state="Training State" if fy<2019 else "Unseen State", declarationType="Synthetic",
                   actual_band=i%6, target=AMOUNTS[i%6]+i)
        rows.append(row)
d = pd.DataFrame(rows)
duplicated_episode = d.disasterNumber.eq("fictional-2015-000")
d.loc[duplicated_episode,"event_group"] = "episode-2019-0"
d.loc[d.disasterNumber.eq("fictional-2018-000"),"end"] = pd.Timestamp("2019-02-01")
outer = d.fyDeclared.eq(2019)
fixture = d.copy()
fixture.loc[outer,"actual_band"] = (fixture.loc[outer,"actual_band"]+3)%6
fixture.loc[outer,"target"] = [AMOUNTS[b]+99 for b in fixture.loc[outer,"actual_band"]]
# The admitted historical reader must not accept the shorter fictional table.
with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp)/"fictional.csv"
    d.to_csv(f,index=False)
    try:
        model.read_table(f)
    except AssertionError:
        pass
    else:
        raise AssertionError("historical 912-row contract accepted fictional table")
a, t, audit, train = model.fit_year(d, 2019)
b, u, audit2, train2 = model.fit_year(fixture, 2019)
assert audit == audit2 and train == train2 and t == u
assert set(train) == set(d.loc[~outer & ~duplicated_episode & ~d.disasterNumber.eq("fictional-2018-000"),"disasterNumber"])
assert len(train)==148 and audit["rejected_earlier_records"]==2
assert len(t)==24 and a.variant.nunique()==17 and len(a)==204
cols = ["predicted_band", "predicted_amount","top_band_probability",*[f"p_band_{i}" for i in range(6)]]
pd.testing.assert_frame_equal(a[cols],b[cols],check_exact=True)
assert not (a.target == b.target).any() and not (a.actual_band == b.actual_band).any()
p=a[cols[3:]].to_numpy()
assert np.isfinite(p).all() and (p>=0).all() and np.allclose(p.sum(axis=1),1)
assert (a.predicted_amount>=0).all()
print(json.dumps(dict(fictional_rows=len(d),held_rows=int(outer.sum()),training_rows=len(train),
                      rejected_earlier_records=audit["rejected_earlier_records"],variants=int(a.variant.nunique()),
                      prediction_rows=len(a),outcome_invariant_fields=len(cols),inner_candidates=len(t)),
                 sort_keys=True))
