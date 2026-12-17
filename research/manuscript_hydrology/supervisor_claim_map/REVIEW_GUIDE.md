# Supervisor-review guide: what the 100-page edition establishes

This guide refers to the staged **Thesis Rare-Band and Streamflow Review Edition.zip** and its `manuscript/Tail_Flow_Review.pdf`. Page numbers are physical PDF pages. The guide does not change the frozen supervisor branch, ZIP or PDF. Read pages 12 and 28 together before quoting the historical benchmark; use the rest of the table to find the result closest to the claim.

| Question | Where to look | What can be defended | What remains unproven |
|---|---|---|---|
| Did the six-band model really score 91.01%? | 12, 28 | The frozen archived replay classified 830/912 in the recorded historical bands and the reported overlay had $5.015M MAE. The four late rules conditioned held-row eligibility on actual outcomes. | Not a deployment-time expectation or target-blind validation. The targets are historical obligations, not aid need or damage. |
| Is the fixed 20× model better for catastrophes? | 29, 33 | On the examined 135-declaration comparison, tail MAE fell from $347.66M to $291.80M. The candidate is preserved. | Its paired 95% interval included zero and removing the largest eligible training episode reversed the tail advantage. No independently confirmed improvement or promotion. |
| Can we trust the uncertainty bands for high obligations? | 34 | One nested dollar-residual arm at nominal 90% covered 281/308 overall but 0/9 at or above $50M. | Overall marginal coverage is not catastrophic-case coverage. These numbers pertain to that arm, not every interval model. |
| Did synthetic data help Bands 5–6? | 56 | On the same examined 376 cases, all three arms had Band 5 recall 0/1. Band 6 recall was 0/3 for real-only and swaps, 1/3 for matched repeats. | No independently confirmed gain, no new historical obligation labels, and a matched repeat is not a new episode. |
| Did upstream flow improve forecasting? | 56 | The longer-lead rule showed retrospective signal in a single already examined 1992 episode; at fresh one-hour lead the local trend was better. The 2,259 overlapping comparisons are not independent events. | No verified real-time gauge receipt, generalizable multi-event forecast result or funding implication. The subsequently recovered NCAR rain guide is a separate source gate, not a new forcing result in the ZIP. |
| Did the AI outperform people? | 36–37, 75 | Scripted simulated policies and an offline prototype expose trade-offs; the prospective design describes a comparison with concealed evaluation evidence. | Scripted rules and scripted vetoes are not participants; no measured human or hybrid effect. Enrollment still needs institutional determination. |
| Does sending more inventory establish complete service? | 100 | The synthetic household example separates deliveries of units from joint kit receipt; its bounds follow the assumed stock and overlap. | No actual household receipts or operational effect. |
| Is the package reproducible? | 71, notebook and manifest | The staged notebook executes checks against pinned inputs; the ZIP also has the manuscript source and offline demos. | Not a clean retraining of every thesis model, independent funding test, or operational or field verification. The 143 reserved FY2025 outcomes remain sealed. |

## Notebook instructions: clarification for the staged edition

The notebook's `REPORT.md` contains a staging-era overlay instruction. **For this complete edition, no overlay and no earlier ZIP are needed.** Extract the single ZIP, open `START_HERE.html` and follow its notebook link. To rerun the companion in an environment with Python, nbformat 5.11.1 and ipykernel 6.30.1 already installed:

```sh
cd notebook
sha256sum -c SHA256SUMS
python -Xfrozen_modules=off -I -B build.py --check
```

The staged release QA already records execution from a clean extraction. This additional scope audit independently checked the page anchors and the 49 self-contained notebook-manifest hashes; it did not rerun model training or duplicate the completed notebook execution. A future edited release should remove the obsolete overlay language from its own README.

Reproduce this guide's checks from the pinned ZIP with `python -IB verify.py '/path/to/Thesis Rare-Band and Streamflow Review Edition.zip' | cmp - CHECK.txt` (Python and Poppler `pdftotext`). ZIP and PDF identities are enforced before extracting text. These are content and integrity checks, not another layout audit.
