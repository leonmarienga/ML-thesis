# T27 clean notebook verification

**Executed and verified.** Companion to [Joint Baseline manuscript table T27](https://github.com/leonmarienga/ML-thesis/blob/7868e1a7c07288625fd6f3c75b8f648873d13fbf/research/manuscript_hydrology/joint_baseline_revision/results.md). The notebook recomputes the four headline streams from six Git-pinned research files: Caldor bulletin metadata, Caldor observations and transition ledgers, fictional lot-routing receipts, fictional advice-rehearsal scoring, and the table source. It refuses altered archive inputs before any metrics are reported.

- All six code cells ran in two fresh Jupyter in-process kernels, each in a fresh OS process and staged evidence root with only the six inputs. The saved executed notebooks and transcripts matched byte for byte. A separate isolated standard-library Python run of the same cell source produced exactly the same text. The default TCP and local socket transports were unavailable in the sandbox; the supported Jupyter in-process kernel required neither. Local-interface discovery emitted a runtime warning, not an error or cell output.
- In a negative test, one appended byte in the geometry pair ledger was refused in cell 1; no executed output file was produced.
- The notebook recomputes six 31-day date mismatches and the 72,091-acre reported size difference; 0.93258 persistence Jaccard and 8,312.84-acre area MAE across 20 adjacent transitions in one fire; 304→322 fictional held receipts; and the +10.16 versus +2.28 percentage-point contrast under the constructed carryover scenario. It also re-enumerates all 1,296 assignments in each of five fictional worlds.
- This is an archive verification, not an independent episode, geometry reacquisition, funding retraining, human-participant experiment, field performance result, or evidence of software deployment. The separate sealed 70-page review package is unchanged. No FY2025 outcomes or frozen Track A files were needed.

## Exact artifacts

| Artifact | SHA-256 |
|---|---|
| `T27.ipynb` | `51059edb0b86484bbed3665edb341d03a62aa1a248ecaec892e4f0b1e02eaa48` |
| `T27.executed.ipynb` | `b717fb9cf7d3f5e0845cc6c91c418eb550fe2a77ebcdd2f8eb2f55d3ebc9be43` |
| `TRANSCRIPT.txt` | `989824dd6f4fd0c7927de2a92c3e1027f2bd356a17e131c4063df0c7ff948bd6` |

## Reproduce

Use a checkout containing the exact six input paths and pins in `cells.py`. From this notebook directory, replace `ROOT` with that checkout's root path. Python 3.12 was tested; the computation needs only its standard library. To open a Jupyter notebook, open `T27.ipynb` with Python 3 and restart and run all cells. The headless Jupyter driver additionally needs the tested execution environment, listed in `requirements-execution.txt`.

```sh
python -I -B build.py rebuilt.ipynb
cmp T27.ipynb rebuilt.ipynb
(cd "$ROOT" && python -I -B /path/to/cells.py) | cmp - TRANSCRIPT.txt
python -I -B execute.py "$ROOT" T27.ipynb replay.ipynb | cmp - TRANSCRIPT.txt
cmp T27.executed.ipynb replay.ipynb
```

The earlier experiments remain in their pinned directories, each with its separate reproduction route. This notebook is ready for the next **separately versioned** research package.
