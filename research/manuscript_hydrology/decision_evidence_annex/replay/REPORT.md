# Offline Appendix L companion notebooks

The 44-page Decision Evidence Revision and its original notebook remain unchanged. This separate companion executes two additional evidence streams in a fresh Python 3.12 in-process Jupyter kernel:

- [Florence evidence at 002c11b](https://github.com/leonmarienga/ML-thesis/tree/002c11b9eda87f3e97cfbfffc3be9379d3be43cf/research/followup_20261128/florence_clock): two editions and six cutoff joins. Physical-time eligibility was early relative to the body issue label in three cutoffs and WMO time in two. No first receipt was authenticated.
- [Fictional integer allocation and arrival sensitivity at 1b07618](https://github.com/leonmarienga/ML-thesis/tree/1b07618454a0d8087dba78f1bf706b3e03ab7845/research/followup_20261128/rq5_common_score): 60 seeded plan/score checks and the larger factorized fixture (floor 5/12, delivery 42). Rebuilt 144 policy-packet rows with two world scores each and independently recomputed all 288 scores and the Table L1 fractions. The oracle uses unavailable world information.

[Appendix_L_Replay.zip](Appendix_L_Replay.zip) contains the unexecuted and executed notebook, the 17 hash-checked input files, the pinned builder, the same in-process notebook runner as the main review edition and the observed dependency list. Extract into a clean directory and run with that Python environment:

```bash
python -I build_notebook.py rebuilt.ipynb
cmp rebuilt.ipynb Appendix_L_Replay.ipynb
python -I -Xfrozen_modules=off run_notebook.py rebuilt.ipynb evidence clean.executed.ipynb
cmp clean.executed.ipynb Appendix_L_Replay.executed.ipynb
```

Verified from a fresh temporary extraction with no checkout; both comparisons match byte for byte. Altering the fixture ZIP rejects the changed input in the first code cell and produces no executed notebook. The first integration exposed a transitive test-module dependency and a mistaken attempt to count the two world scores as two physical rows in the CSV; the corrected allowlist includes the dependency and the notebook checks 144 rows × 2 world scores. The source experiments were not modified.

This replay does not cover the Saint Helena or Garissa pipelines, model refitting, forecasts from independent disasters, actual deliveries or participant effects. No Track A or FY2025 outcome input is needed.
