# Record Identity and Measurement Range: T32/T33 verification notebook

**Status:** executed and matched byte for byte in two fresh extracted directories, each using a new Python process and in-process Jupyter kernel. The six code cells run offline on nine exact inputs; INPUTS.json records the source commit, path, Git blob, byte length, and SHA-256 for each. This is a scoped companion for the 84-page review proof, not a new full release.

| Check | Recomputed result and scope |
|---|---|
| T32 fictional catastrophic error | Enumerated 44,921 scenario/completion pairs and matched all five count and MAE endpoint sets with exact rational arithmetic. Mature tail difference −20; unresolved eventual tail −50 to +70/3 fictional million units. The unbounded grid uses 150 only as an exact representative of the constant upper plateau. Not a confidence interval or independent real-world validation. |
| T32 documentary warning clocks | Matched issue to retrospective touchdown: Moore 16 and Joplin 17 minutes. Named city references give 36 and 19; selecting the wrong Joplin storm gives 27. Moore city time was inferred from a published lead. Neither named city endpoint proves recipient receipt or a comparable city-wide exposure time. |
| T33 shipment and funding record identity | Nine copies of three actions produce $54.882M when double-counted versus $18.294M when keyed. Three purpose-only comparisons and zero keyed narrative matches; similar truck counts do not identify shipments or prove receipt. No final declaration obligation inferred. |
| T33 synthetic instrument ranges | Aggregated 135 unique rows. In-family alert ambiguity: 24/36 at base and with a low-input probe, 0/36 with a higher-input probe. The excluded law was covered in 2/9 base cases and produced nine abstentions after the high probe. Fictional ledger checks, not a model refit or field validation. |
| T33 study fixture | Checked 27 stock transitions and recomputed the dimensions of the archived 36-restart/81-exit matrix. This does not re-execute atomic transaction tests, browser tests or a human study. |

A changed forms input was refused in the first code cell, before the notebook was produced. The executed Notebook format v4 file, source cells and transcript are included. Other T32/T33 evidence, including browser export and the original subprocess exit runs, remains in its separate evidence reports. Frozen Track A and all FY2025 outcomes were not read. No human data, operational claim, model promotion or submission.

## Replay

Tested with Python 3.12.16, ipykernel 6.30.1, IPython 9.19.1 and nbformat 5.11.1. Copy the whole folder into a writable location. For manual use, open Record_Range_Verification.ipynb in an ordinary Python 3 Jupyter environment and run it from that folder. The checked build uses ipykernel's in-process API and requires no server, network sockets, or remote files. TCP kernel startup was not available in the hosted sandbox.

```sh
sha256sum -c SHA256SUMS
python -I -Xfrozen_modules=off build.py --check > replay.actual
cmp REPLAY.txt replay.actual
```
