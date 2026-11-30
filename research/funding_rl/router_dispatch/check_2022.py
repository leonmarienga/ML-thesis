"""Check only the previously failing archived route, with an unchanged tolerance."""
import hashlib
import json
import os
from pathlib import Path
import platform

import numpy as np
import pandas as pd
import scipy
import sklearn
from threadpoolctl import threadpool_info

import baseline as b
import oof
from diagnose_nested import PINS

d=Path("pins")
b.require(all(b.identity(d/p)==sha for p,sha in PINS.items()),"Input pin changed")
b.guarded_years(d/"forward_predictions.csv")
env=oof.setup(d)
source=env["read_table"](d/"cohort_features.csv")
year=2022
train,held=env["split"](source,year)
roster=pd.read_csv(d/"forward_training_roster.csv").query("test_year==@year")
b.require(sorted(train.disasterNumber)==sorted(roster.disasterNumber),"Archived roster differs")
archive=pd.read_csv(d/"forward_predictions.csv").query("variant=='nested_metadata'").set_index("disasterNumber",verify_integrity=True)
b.require(np.array_equal(archive.loc[held.disasterNumber,"fyDeclared"],held.fyDeclared),"Archived held year")
config=pd.read_csv(d/"nested_hyperparameters.csv").query("arm=='metadata' and year==@year and selected_band_model")
b.require(len(config)==1,"Expected an unambiguous archived family")
p,_=env["fit_predict"](train,oof.masked(held),env["META"],config.family.iloc[0],int(config.parameter.iloc[0]))
expected=archive.loc[held.disasterNumber,[f"p_band_{i}" for i in range(6)]].to_numpy()
err=float(np.max(np.abs(p-expected)))
changed=int(np.sum(p.argmax(1)!=expected.argmax(1)))
result={"scope":"FY2022-only archived replay; no change to the six-fold transfer gate",
        "probability_absolute_tolerance":1e-12,"matches_fixed_fold":err<=1e-12 and changed==0,
        "outer_held_n":len(p),"max_abs_probability_error":err,"argmax_changes":changed,
        "archive_config":[str(config.family.iloc[0]),int(config.parameter.iloc[0])],
        "probability_bytes_sha256":hashlib.sha256(np.ascontiguousarray(p).tobytes()).hexdigest(),
        "python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,"pandas":pd.__version__,"sklearn":sklearn.__version__,
        "env":{k:os.environ.get(k) for k in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","OPENBLAS_CORETYPE","NPY_DISABLE_CPU_FEATURES"]},
        "observed_blas_coretypes":[x["architecture"] for x in threadpool_info() if "architecture" in x]}
print(json.dumps(result,indent=2))
