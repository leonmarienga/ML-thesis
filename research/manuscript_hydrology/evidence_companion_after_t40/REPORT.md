# Post-review evidence companion: clean notebook replay

This separately versioned Jupyter notebook places four recent checks in one reviewer workflow. It does not replace the sealed T33 review package or claim broader reproducibility than the tests below. All input bytes are bundled under `inputs/`. `INPUTS.json` records source paths, the source commit, Git blobs and SHA-256 digests.

| Study and source | Executed check | Scope limit |
| --- | --- | --- |
| [Charleston archive](https://github.com/leonmarienga/ML-thesis/blob/1eba9502c0e0b74899f5071db06d76256e9d6e0a/research/physical/charleston_interval_gate/REPORT.md) | Recomputed the 96 common hours, 0.019 m Idalia peak difference, and the withheld Matthew comparison from exact NOAA responses. | Matched archival support, not delivery time or forecast skill. |
| [FY2027 discovery](https://github.com/leonmarienga/ML-thesis/blob/0523dbf287224c9bd574912ce7ce3810e74d17f8/research/funding_rl/forward_fy27_oct_nov/REPORT.md) | Replayed 68 area records, 13 distinct declarations, no mirror matches, and independently counted 27 overlapping date pairs. | No monetary labels or independent funding validation; the source report, not the notebook, checks the Bavi notice bytes. |
| [Synthetic runoff intervals](https://github.com/leonmarienga/ML-thesis/blob/11c7fdd81e8047b3a9b8b0afe91e38c48d82fc3f/research/synthetic/swmm_report_support/REPORT.md) | Re-aggregated exact fine-grid phase maxima and threshold losses at three reporting intervals from archived simulation output. | Does not compile or run SWMM; no actual field peaks. |
| [Offline dispatch trace](https://github.com/leonmarienga/ML-thesis/blob/025c8a4493fd5d646c2df75259221e73e4ac1107/research/followup_20261128/rq5_sealed_score_reconciliation/REPORT.md) | Recomputed six displayed scores and replayed the feasible-set check from actual saved browser text. | No new browser test, human participants or operational deployment. |

**Run:** Open `Evidence_Companion.executed.ipynb` in Jupyter and start the kernel from this directory, or use:

```sh
sha256sum -c SHA256SUMS
python -I -B -Xfrozen_modules=off build.py --check > fresh.txt
cmp TRANSCRIPT.txt fresh.txt
```

The five code cells were executed twice from newly staged directories and clean child-process environments on Linux using the already installed Python 3.12.16 Jupyter stack: nbformat 5.11.1, ipykernel 6.30.1 and IPython 9.19.1. Both runs produced identical notebook and transcript bytes. A one-byte change to the Idalia hourly capture was refused before any analysis or notebook output. The notebook's executed SHA-256 is `bb754898a05e9ab93d24ab26baf4c5145c5f3b249eb1f91b2c61e0c1af095b50`. No model retraining or change to the 143-case FY2025 embargo, frozen Track A or delivered reviewer edition.
