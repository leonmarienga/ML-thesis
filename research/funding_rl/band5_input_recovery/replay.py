"""Replay only the six archived Band 5 rows with the pinned legacy functions."""
import csv
import hashlib
import importlib.metadata as md
import io
import json
import os
from pathlib import Path
import sys
from zipfile import ZipFile

p=Path(__file__).resolve().parent
assert len(sys.argv)==5,"usage: replay.py INPUT_DIR CODE_DIR VERIFIED_WORKBOOK OUTPUT_JSON"
inputs,code,workbook,out=map(lambda s:Path(s).resolve(),sys.argv[1:])
def sha(path):
    with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
pins={workbook:"20fba55d9c926cefae3b6c2c514a733a315718c6f851108ce5ca574cd7085111",
      inputs/"track_a_base.zip":"abb6689cdc2b1c59bffcf80dc08ce9bb3dd2af1a0a4fc443e843adce605cdb6a",
      inputs/"mission_composition_features.csv":"48ac4da629bfe40b814a5d71b439aa0bc8a8e98a85f1845de3d9e8a674e868d2",
      inputs/"frozen_declaration_scale_features.csv":"eb686f131818325b48a357f7503edbbedc0d44b940d554f0d4c5110ff9464137",
      code/"legacy_tempv2.py":"1c6b0a917f6573013428a030c13803f7066fd04d93c71a218fc1c66346a2948b",
      code/"nonbio_830_router_amount_specialists.py":"96344f66fda0ce928c5f17d4b559bc34c88f3b23d3468e833e8d10cfad40e33b"}
assert all(sha(k)==v for k,v in pins.items())
deps=("numpy","pandas","scikit-learn","openpyxl","catboost","lightgbm")
versions={};missing=[]
for dep in deps:
    try:versions[dep]=md.version(dep)
    except md.PackageNotFoundError:missing.append(dep)
if missing:
    sys.exit("Fresh fit not attempted; missing approved runtime packages: "+", ".join(missing))
import pandas as pd
import numpy as np
# The checked workbook belongs to the original 971-case frame, not to the
# current repository default. Confirm the roster from only ID/year first.
guard=pd.read_excel(workbook,usecols=["disasterNumber","fyDeclared"])
assert len(guard)==971 and guard.disasterNumber.is_unique and set(guard.fyDeclared.astype(int))==set(range(2010,2025))
# Both legacy imports create output folders. Keep them in current scratch
# only; the legacy main is never executed, and this replay queries no API.
sys.path.insert(0,str(code))
import legacy_tempv2 as legacy
import nonbio_830_router_amount_specialists as historical
legacy.MASTER=workbook
legacy.COMP=inputs/"mission_composition_features.csv"
legacy.SCALE=inputs/"frozen_declaration_scale_features.csv"
with ZipFile(inputs/"track_a_base.zip") as z, z.open("predictions.csv") as f:
    expected=pd.read_csv(f)
assert expected.disasterNumber.is_unique and len(expected)==912 and max(expected.fyDeclared)==2024
assert sum(expected.router_pred==expected.actual_band)==830
d,feat=legacy.load_data()
assert d.disasterNumber.is_unique
d=d[d.disasterNumber.isin(expected.disasterNumber)].copy()
assert len(d)==912 and set(d.fyDeclared.astype(int))==set(guard.fyDeclared.astype(int))
assert np.isfinite(d.target).all()
d=d.merge(expected[["disasterNumber","actual_band","router_pred","target"]].rename(columns={"target":"archived_target"}),on="disasterNumber",validate="one_to_one",sort=False)
assert np.max(np.abs(d.target.astype(float)-d.archived_target.astype(float)))<.005
d=d.drop(columns=["archived_target"])
band="200-500M"
need=d[(d.router_pred==band)|(d.actual_band==band)]
assert len(need)==6 and sum(d.actual_band==band)==5
observed={}
for year,t in need.groupby("fyDeclared",sort=True):
    year=int(year)
    p0,m0=historical.predict_200_500(d,feat,t,year)
    other=d.copy()
    other.loc[other.fyDeclared.astype(int)==year,"target"]=777_777_777
    p1,m1=historical.predict_200_500(other,feat,t,year)
    assert np.array_equal(p0,p1) and m0==m1,"held-dollar mutation changed the historical amount wrapper"
    for k,x,lab in zip(t.disasterNumber,p0,m0,strict=True):observed[k]=(float(x),lab)
assert len(observed)==6
rows={}
for key,chosen,col,mcol in (("routed","router_pred","accepted_stack_prediction","accepted_stack_method"),
                            ("true_band","actual_band","oracle_band_accepted_prediction","oracle_band_method")):
    zz=expected[expected[chosen]==band]
    m=[(abs(observed[r.disasterNumber][0]-float(getattr(r,col))), observed[r.disasterNumber][1]==getattr(r,mcol))
       for r in zz.itertuples(index=False)]
    rows[key]={"n":len(m),"archive_amount_max_abs_difference_usd":max(a for a,_ in m),
               "equal_amount_within_cent":sum(a<=.01 for a,_ in m),"branch_matches":sum(b for _,b in m)}
with out.open("x") as f:
    json.dump({"versions":versions,"scoring":"historical leave-fiscal-year-out only","checked":rows,
               "held_year_dollar_mutation_exact":True,
               "all_routed_rows_match":rows["routed"]["equal_amount_within_cent"]==rows["routed"]["branch_matches"]==6,
               "all_true_band_rows_match":rows["true_band"]["equal_amount_within_cent"]==rows["true_band"]["branch_matches"]==5},f,indent=2,sort_keys=True)
    f.write("\n")
