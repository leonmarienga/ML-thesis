# Appendix T: Executed evidence verification

[Editable notebook](Appendix_T.ipynb) and [executed notebook](Appendix_T.executed.ipynb) trace Table T1 in the [integrated six-chapter manuscript](../REPORT.md). This is a bounded archive audit. It replays the four NWS products against existing snapshots, recomputes seed medians from a synthetic swath score ledger, and reruns and independently verifies all 576 simulated dispatch rows. It checks exact funding-admission and browser artifacts without redoing live source acquisition, fitting swath models, or exercising the browser here.

## Run offline

Stage the 16 repository-relative files listed in [MANIFEST.tsv](MANIFEST.tsv) under a local `stage/` folder, from commit `f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5`. Git blob IDs were confirmed from that exact remote commit. With a repository copy, `git show COMMIT:REPO_PATH` retrieves each file. Keep this manifest, notebook and scripts next to the stage; no other files belong under `stage/`.

- Run all cells in a Python notebook kernel from this folder, or run `python -B -I execute.py` with Python 3.12, nbformat 5.11.1 and ipykernel 6.30.1. This writes the executed notebook using a non-listening kernel.
- Run `python -B -I -S execute.py --plain` to compare all seven stdout streams and execution counts to the saved Jupyter copy, using only the standard library.
- Run `python -B -I -S check_mapping.py path/to/revised.md` to verify nine result anchors on the exact manuscript source. `python -B -I -S make_notebook.py` regenerates the editable notebook.

The two clean kernel executions matched byte-for-byte; the standard-library replay matched, and changed, missing and extraneous evidence each failed before scoring. [Verification receipt](verification.txt). No raw FEMA funding outcome is present, and none was opened. The result does not establish operational access to a historical report, access to the missing government ledger, field transfer, improved humanitarian service or a human–AI effect.
