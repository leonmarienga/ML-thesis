# Appendix S · Executed reproduction notebook

[Executed notebook](Appendix_S.executed.ipynb) and [editable notebook](Appendix_S.ipynb) provide a clean run of the decision-evidence follow-up. The notebook uses only the 17 [manifest files](manifest.json) from the exact listed research commit. Four fictional calculations rerun: paired monetary-error bounds, serial-store independent product-kernel verification, joint-demand reserve placement, and paired randomization with missing scores. The Ahero/Nyando and browser evidence use pinned documentary/QA receipts rather than fresh network or browser runs.

## Run from a clean workspace

Place the 17 exact repository bytes under `stage/` at the paths in the manifest. With an authorized local checkout, `git show COMMIT:REPO_PATH` from that checkout yields each file. Copy this notebook, the manifest and replay script next to the stage. Do not put unrelated files under it. The first cell rejects altered, missing and extra files before any analysis. The source notebook can then Run All in a Python kernel rooted at that folder. The verified, non-listening Jupyter shell replay is:

```sh
python -B -I execute.py
python -B -I -S execute.py --plain
python -B -I -S check_mapping.py path/to/appendix-s-manuscript.md
```

For the first command, use Python with nbformat 5.11.1 and ipykernel 6.30.1 (tested on Python 3.12). It writes the executed counterpart. The second uses only the standard library and compares seven output streams to the existing executed copy. The third checks the pinned [manuscript source revision](../REPORT.md) against the final cell. The checked-in editable notebook can be regenerated with `python -B -I make_notebook.py`.

Two clean in-process Jupyter runs matched byte-for-byte. The isolated standard-library execution matched all seven streams, and altered, absent or extra evidence was rejected. Table S1 mapping checks 14 named anchors over five rows, not every sentence or raw-data provenance. No observed funding, raw hydrograph, participant records, operational test, full model retraining or embargoed FY2025 outcomes. The delivered 56-page package remains unchanged.
