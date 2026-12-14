"""Replay immutable historical fit functions from an independently hash-pinned sparse input."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys

ROOT=Path(__file__).resolve().parent
SOURCE_GIT_BLOB="1274fa8381abc34032b55bba4d78e71999f515a9"
SOURCE_SHA="319a45fc486dbf1dc07e3b7190256575cca9031144ecdac294d86b008f8b0e92"
CODE_SHA="292c2be71573f8b409e77466d44ee9252558569561015f1acb60215a4b88897a"
PLAN_SHA="cb7e89b0d1454e5ab765cc4de288444c5269830b26e2bef703313d67343f7c3e"
ARC_SHA="e767068312df2475c20177a860dcb1824f70656c90c650bd5150fdf560537ee8"
def check(path, expected):
    b=path.read_bytes()
    if hashlib.sha256(b).hexdigest()!=expected:
        raise SystemExit("Checksum mismatch: "+path.name)
    return b
p=argparse.ArgumentParser()
p.add_argument("cohort",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
check(ROOT/"target_blind_router.py",CODE_SHA)
check(ROOT/"PROTOCOL.md",PLAN_SHA)
arch=json.loads(check(ROOT/"ARCHIVED_SUMMARY.json",ARC_SHA))
b=check(a.cohort,SOURCE_SHA)
if hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()!=SOURCE_GIT_BLOB:
    raise SystemExit("Input Git object mismatch")
sys.path.insert(0,str(ROOT))
import target_blind_router as m
assert (m.np.__version__,m.pd.__version__,m.sklearn.__version__)==("2.5.5","2.3.3","1.9.1")
meta, labels=m.input_tables(a.cohort)
a.output.mkdir()
pred, audit, training=m.stress_test(meta,labels)
(a.output/"predictions_without_labels.csv").write_bytes(m.encode_output(pred))
audit.to_csv(a.output/"forward_fold_checks.csv",index=False)
training.to_csv(a.output/"training_roster.csv")
joined=pred.join(labels,how="left",validate="one_to_one")
assert joined[m.Y].notna().all()
m.save_results(joined,pred,audit,training,a.output,None)
result=json.loads((a.output/"summary.json").read_text())
# Only the patch version of the interpreter may differ. Prediction identity
# remains an exact string comparison; no probability tolerance introduced.
changed=[k for k in sorted(set(result)|set(arch)) if result.get(k)!=arch.get(k)]
summary={"held_prediction_byte_digest_matches":result["prediction_csv_sha256"]==arch["prediction_csv_sha256"],
         "summary_keys_different":changed,"runtime":platform.python_version(),
         "archived_runtime":arch["python"],"prediction_digest":result["prediction_csv_sha256"],
         "outcome_stress_origins":result["held_outcome_stress_origins_passed"],
         "independent_promotion_gate":result["independent_replication_priority_gate_met"]}
(a.output/"receipt.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
if set(changed)-{"python"}: raise SystemExit("Archived comparison differs: "+", ".join(changed))
