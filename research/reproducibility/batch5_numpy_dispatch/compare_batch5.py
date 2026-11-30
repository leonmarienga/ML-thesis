"""Verify the exact Batch 5 ablation output sets, with the original CI comparator."""
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

FILES = {"metrics.csv","paired.csv","membership.csv.gz","predictions.csv.gz"}
def content(path):
    value = path.read_bytes()
    return gzip.decompress(value) if path.suffix == ".gz" else value

reference = Path("reference")
assert {p.name for p in reference.iterdir()} == FILES
results = {}
for mode in ("mask_off","mask_on"):
    root = Path(mode)
    assert {p.name for p in root.iterdir()} == FILES
    diffs = {}
    for file in sorted(FILES):
        current, expected = root / file, reference / file
        a, b = pd.read_csv(current), pd.read_csv(expected)
        numeric = b.select_dtypes(include="number").columns
        pd.testing.assert_frame_equal(a.drop(columns=numeric), b.drop(columns=numeric), check_exact=True)
        passed = True
        try:
            pd.testing.assert_frame_equal(a, b, check_exact=False, rtol=1e-6, atol=1e-6)
        except AssertionError:
            passed = False
        mismatches = {}
        for col in numeric:
            x, y = a[col], b[col]
            mask = ~np.isclose(x,y,rtol=1e-6,atol=1e-6,equal_nan=True)
            if mask.any():
                mismatches[col] = {"count":int(mask.sum()), "maximum_abs_difference":float((x-y)[mask].abs().max())}
        cv, ev = content(current), content(expected)
        diffs[file] = {"exact_csv_bytes": cv == ev, "row_count": len(a), "matched_original_ci_tolerance":passed,
                       "csv_sha256":hashlib.sha256(cv).hexdigest(),"reference_csv_sha256":hashlib.sha256(ev).hexdigest(),
                       "outside_tolerance":mismatches}
        if file == "paired.csv":
            diffs[file]["confidence_intervals_include_zero"] = int((a.p025.le(0) & a.p975.ge(0)).sum())
    results[mode] = diffs
print(json.dumps(results, indent=2))
