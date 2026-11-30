#!/usr/bin/env python3
"""Diagnose the frozen Batch 11 inner selector only, never train outer models."""
import argparse
import ast
import json
import os
from pathlib import Path
import platform
import re
import sys
import types

import joblib
import numpy as np
import pandas as pd
import scipy
import sklearn
from threadpoolctl import threadpool_info

# These five AST assignments in the frozen geospatial module are independent
# literals. Use the exact source nodes; no geospatial operation is involved in
# the inner selector and no alternate model code is provided.
CONSTANTS = {"BANDS", "CUTS", "EXPOSURE", "PHYSICAL", "PROXY"}
def supply_literal_constants():
    key = "thesis_hazard_features"
    original = Path(f"analysis/{key}.py")
    tree = ast.parse(original.read_bytes())
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            name = getattr(node.targets[0], "id", None)
            if name in CONSTANTS:
                constants[name] = ast.literal_eval(node.value)
    assert set(constants) == CONSTANTS
    m = types.ModuleType(key)
    m.__dict__.update(constants)
    sys.modules[key] = m

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--literal-geospatial-constants", action="store_true")
    args = p.parse_args()
    if args.literal_geospatial_constants:
        supply_literal_constants()
    sys.path.insert(0, str(Path("analysis").resolve()))
    from thesis_coverage_specialists import ENDPOINTS, YEARS, archive, choose, get_split
    args.out.mkdir(parents=True, exist_ok=True)
    d = archive()
    choices, records = [], []
    for endpoint in ENDPOINTS:
        for year in YEARS:
            train, held = get_split(d, year, endpoint)
            if held.empty:
                continue
            arm, details = choose(d, train, year, endpoint)
            records.extend(details)
            choices.append({"endpoint": endpoint, "outer": year, "arm": arm})
    fresh = pd.DataFrame(records)
    fresh.to_csv(args.out / "inner_selection.csv", index=False)
    expected = pd.read_csv("reference/inner_selection.csv")
    keys = ["endpoint", "outer_origin", "arm", "inner_origins", "inner_validation_n", "inner_tail_groups", "selected_by_gate"]
    pd.testing.assert_frame_equal(fresh[keys], expected[keys], check_exact=True)
    differences = []
    for key in ("inner_mae","inner_tail_mae","reference_mae","reference_tail_mae"):
        a, b = fresh[key], expected[key]
        different = ~np.isclose(a, b, atol=1e-7, rtol=1e-7)
        for idx in np.flatnonzero(different):
            differences.append({**fresh.iloc[idx][keys].to_dict(), "metric": key,
                                "replay_minus_archived_usd": float(a[idx]-b[idx])})
    pd.DataFrame(differences).to_csv(args.out / "differences.csv", index=False)
    pools = [{k:v for k,v in d.items() if k != "filepath"} for d in threadpool_info()]
    cpu = Path("/proc/cpuinfo").read_text()
    env = {k:os.environ.get(k) for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "OPENBLAS_CORETYPE", "NPY_DISABLE_CPU_FEATURES")}
    meta = {"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,
            "pandas":pd.__version__,"sklearn":sklearn.__version__,"joblib":joblib.__version__,
            "machine":platform.machine(),"cpu":re.search(r"model name\s*:\s*(.+)",cpu)[1],
            "env":env,"threadpools":pools,"choices":choices,"eligibility_flags_matched":len(fresh),
            "nonmatching_numeric_entries":len(differences),"literal_geospatial_constants":args.literal_geospatial_constants}
    (args.out / "metadata.json").write_text(json.dumps(meta,indent=2)+"\n")

if __name__ == "__main__":
    main()
