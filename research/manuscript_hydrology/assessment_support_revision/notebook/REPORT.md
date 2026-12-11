# Executed T30/T31 notebook: selected evidence replay

The [80-page review proof](../formatted/REPORT.md) has a companion executed notebook for seven scoped checks. It reads exactly eight source files recorded by commit, Git blob and SHA-256 in [INPUTS.tsv](INPUTS.tsv). It rechecks two Ian status differences and Helene edition eligibility; Ellicott point-gauge scaling; the distinction between fictional probability scoring and alerts; site- versus district-level fairness; expected service for the exact native JSON example using its separate assumptions; and missing-final bounds for the scripted three-arm comparison.

Two fresh in-process Jupyter kernels on separate staged roots produced identical executed notebook bytes and seven stdout transcripts. The same Python cells ran outside Jupyter with identical stdout. A one-byte change to the authentic reach CSV and an additional unregistered evidence file failed in the initial guard. The notebook does not rerun each parent study, browser downloads, earlier notebooks, model training or any live data access. It does not claim field, participant or forecast effectiveness and does not read any reserved outcomes.

## Replay

From this directory, using the eight bundled snapshots:

```sh
python -I -B stage.py clean-stage
python -I -B build.py rebuilt.ipynb
cmp T30_T31.ipynb rebuilt.ipynb
python -I -B execute.py clean-stage rebuilt.ipynb executed.ipynb > checked.txt
cmp T30_T31.executed.ipynb executed.ipynb
cmp TRANSCRIPT.txt checked.txt
(cd clean-stage; python -I -B ../cells.py) | cmp TRANSCRIPT.txt -
```

The kernel check used Python 3.12.16, nbformat 5.11.1, ipykernel 7.4.0, and nbclient 0.11.0 in the existing pinned notebook environment. The verifier cells themselves use only the Python standard library. The executed SHA-256 is `2117151feec412bb984afd15b74061df7e04854eb8d74be2443e7bff95c12ad3`; the transcript SHA-256 is `07ca0918c09ee6fef884ec4ffdde0c0ad5f4f3b4925b1d438d5b1045b2de071c`. This supplements the newer manuscript proof without altering the full package already handed off.
