#!/usr/bin/env python3
"""Apply the unchanged Batch 11 CI comparator and report diagnostics."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
import pandas as pd

NUM = ["inner_mae", "inner_tail_mae", "reference_mae", "reference_tail_mae"]
KEY = ["endpoint", "outer_origin", "arm"]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("runs", nargs="+", type=Path)
p.add_argument("--expected", default="reference/inner_selection.csv", type=Path)
a = p.parse_args()
arch = pd.read_csv(a.expected)
out = {}
for run in a.runs:
    path = run / "inner_selection.csv"
    replay = pd.read_csv(path)
    pd.testing.assert_frame_equal(replay.drop(columns=NUM), arch.drop(columns=NUM), check_exact=True)
    passed = True
    try:
        pd.testing.assert_frame_equal(replay, arch, check_exact=False, rtol=1e-7, atol=1e-7)
    except AssertionError:
        passed = False
    diffs = {}
    for col in NUM:
        x, y = replay[col], arch[col]
        fail = ~np.isclose(x, y, rtol=1e-7, atol=1e-7, equal_nan=True)
        hit = replay.loc[fail, KEY].copy()
        hit["replay_minus_archive_usd"] = (x-y)[fail]
        diffs[col] = {"outside_tolerance":int(fail.sum()),"max_abs_difference_usd":float((x-y).abs().max()),
                      "ids":hit.to_dict("records")}
    out[run.name] = {"passed_original_ci_comparator":passed,"exact_decision_fields":len(replay),
                     "sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"metrics":diffs}
json.dump(out,sys.stdout,indent=2)
print()
