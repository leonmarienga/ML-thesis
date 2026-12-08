"""Verify a band-count rerun against its pinned evidence; no other study implied."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

VERSION_KEYS = ("python", "numpy", "pandas", "scipy", "sklearn")
SUMMARY_SHA = "17862e48ccaa0948f112d3d72ded0e855f8308a42344a3e48c441ccf5a3d15ba"
CSV_SHA = "fab1c877f7c62079f4d6131bb7aa7e37aa0ee5a2d80c39ed3fb5979cac39d126"

def digest(b):
    return hashlib.sha256(b).hexdigest()

def need(v, label):
    if not v:
        raise ValueError(label)

def main():
    pin, docs, arch = map(Path,sys.argv[1:])
    base_raw = gzip.decompress((pin/"band_results.json.gz").read_bytes())
    ledger = gzip.decompress((pin/"band_predictions.csv.gz").read_bytes())
    need(digest(base_raw) == SUMMARY_SHA and digest(ledger) == CSV_SHA, "Archive byte pin failed")
    need(len(ledger.splitlines()) == 4889, "Ledger row count")
    archive = json.loads(base_raw)
    csv_name, json_name = "band_predictions.csv", "band_results.json"
    receipt = {"ledger_sha256":CSV_SHA,"ledger_rows":4888,"pinned_summary_sha256":SUMMARY_SHA}
    for label, path in (("documented_libraries",docs),("archived_libraries",arch)):
        need((path/csv_name).read_bytes() == ledger, f"{label}: prediction bytes differ")
        output = (path/json_name).read_bytes()
        rerun = json.loads(output)
        need(set(archive)==set(rerun), f"{label}: summary fields differ")
        need(all(archive[k]==rerun[k] for k in archive if k not in VERSION_KEYS), f"{label}: non-version field differs")
        # Verify raw bytes after replacing only top-level JSON version values.
        need(base_raw == (json.dumps({**rerun,**{k:archive[k] for k in VERSION_KEYS}},indent=2,sort_keys=True)+"\n").encode(),
             f"{label}: normalized summary bytes differ")
        receipt[label] = {
            "version_fields_different":[k for k in VERSION_KEYS if archive[k]!=rerun[k]],
            "versions":{k:rerun[k] for k in VERSION_KEYS},
            "raw_summary_sha256":digest(output),
            "exact_prediction_bytes":True,"exact_summary_bytes_after_version_only_normalization":True,
        }
    receipt["archive_versions"] = {k:archive[k] for k in VERSION_KEYS}
    print(json.dumps(receipt,indent=2,sort_keys=True))

if __name__ == "__main__":
    main()
