"""Validate candidate bytes and compute only pre-FY2025 archived Band 5 diagnostics."""
import csv
import hashlib
import io
from pathlib import Path
from statistics import mean
import sys
from zipfile import ZipFile
import json
from collections import Counter

inp, cohort=map(Path,sys.argv[1:])
def hash_path(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
names={"mission_composition_features.csv":"48ac4da629bfe40b814a5d71b439aa0bc8a8e98a85f1845de3d9e8a674e868d2",
       "mission-composition-results.zip":"f364d5061fd6afbc4b9d7c03f4cdb617a05d4be13ac5844f3a09c62978d0b4c5",
       "track_a_base.zip":"abb6689cdc2b1c59bffcf80dc08ce9bb3dd2af1a0a4fc443e843adce605cdb6a",
       "frozen_declaration_scale_features.csv":"eb686f131818325b48a357f7503edbbedc0d44b940d554f0d4c5110ff9464137"}
for k,v in names.items():assert hash_path(inp/k)==v
assert hash_path(cohort)=="319a45fc486dbf1dc07e3b7190256575cca9031144ecdac294d86b008f8b0e92"
with (inp/"mission_composition_features.csv").open() as f:
    records=csv.reader(f)
    header=next(records)
    assert header[0]=="disasterNumber" and len(set(header))==len(header)==752
    assert not any(any(t in x.lower() for t in ("dollar","amount","obliga","funding","target")) for x in header)
    comp={}
    for r in records:
        assert len(r)==len(header)
        key=int(r[0])
        assert key not in comp
        comp[key]=None
with ZipFile(inp/"mission-composition-results.zip") as z:
    assert z.namelist().count("mission_composition_features.csv")==1
    with z.open("mission_composition_features.csv") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==names["mission_composition_features.csv"]
with cohort.open() as f:
    pairs={}
    for r in csv.DictReader(f):
        n=int(r["disasterNumber"]); y=int(r["fyDeclared"])
        assert n not in pairs and 2010<=y<=2024
        pairs[n]=(y,r["incidentType"]!="Biological",r["event_group"])
assert len(comp)==len(pairs)==971 and comp.keys()==pairs.keys()
scale={}
with (inp/"frozen_declaration_scale_features.csv").open() as f:
    for row in csv.DictReader(f):
        k=int(row["disasterNumber"])
        assert k not in scale
        scale[k]=None
assert set(scale)<=set(pairs)
with ZipFile(inp/"track_a_base.zip") as z, z.open("predictions.csv") as f:
    rd=csv.DictReader(io.TextIOWrapper(f,encoding="utf-8"))
    rows={}
    for r in rd:
        k=int(r["disasterNumber"])
        assert k not in rows and pairs[k][0]==int(r["fyDeclared"]) and pairs[k][1]
        rows[k]=r
def view(rs,pred,method):
    y=lambda r:float(r["target"])
    def mae(k):return mean(abs(float(r[k])-y(r)) for r in rs)
    return dict(n=len(rs),source_connected_groups=len({pairs[int(r["disasterNumber"])][2] for r in rs}),
                archived_amount_mae=mae(pred), routed_stack_mae=mae("accepted_stack_prediction"),
                routed_median_baseline_mae=mae("router_band_median_prediction"),branch_counts=Counter(r[method] for r in rs))
assert len(rows)==912 and sum(r["actual_band"]==r["router_pred"] for r in rows.values())==830
band="200-500M"
routed=[r for r in rows.values() if r["router_pred"]==band]
actual=[r for r in rows.values() if r["actual_band"]==band]
overlap=[r for r in routed if r["actual_band"]==band]
assert (len(routed),len(actual))==(6,5)
isbranch=lambda s:s in ("target_free_200_300_specialist","target_free_300_500_specialist")
for r in overlap:
    assert r["oracle_band_accepted_prediction"]==r["accepted_stack_prediction"] and r["oracle_band_method"]==r["accepted_stack_method"]
assert all(isbranch(r["accepted_stack_method"]) for r in routed)
assert all(isbranch(r["oracle_band_method"]) for r in actual)
z={"input_ids":len(comp),"input_feature_columns_after_id":len(header)-1,"standalone_and_zipped_csv_exact_bytes_agree":True,
   "roster_fy_min":min(x[0] for x in pairs.values()),"roster_fy_max":max(x[0] for x in pairs.values()),
   "scale_join":{"matched_all":len(scale),"matched_nonbiological":len(set(scale)&rows.keys()),
                 "matched_specialist_union":sum(k in scale for k in {int(r["disasterNumber"]) for r in routed+actual})},
   "archived_routed":view(routed,"accepted_stack_prediction","accepted_stack_method"),
   "archived_true_band_oracle":view(actual,"oracle_band_accepted_prediction","oracle_band_method"),
   "overlap_declarations":len(overlap),"unique_replay_rows_required":len(actual)+len(routed)-len(overlap),
   "original_actions_bytes_identity":"unverified",
   "new_model_fit":False}
print(json.dumps(z,sort_keys=True,indent=2))
