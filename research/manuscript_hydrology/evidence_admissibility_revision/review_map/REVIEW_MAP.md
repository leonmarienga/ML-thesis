# Supervisor review map: 75-page Evidence Admissibility edition

Use this with the *Evidence Admissibility* edition, [sealed at 7fa967b](https://github.com/leonmarienga/ML-thesis/blob/7fa967be3cebc74670b5d225358ea695d129c77c/research/manuscript_hydrology/evidence_admissibility_revision/release/REPORT.md). Page numbers below refer to the PDF viewer's page count starting at 1. This is a separate review aid; the ZIP and manuscript are unchanged. It does not request approval to deploy, recruit or submit.

## Where to start

1. **Pages 47–49:** read the conclusions against the five research questions on pages 3–4.
2. **Pages 11, 22–23 and 27–28:** check the main funding result, its information boundary, and the uncertainty counterexample.
3. **Pages 21–22 and 40:** read the new evidence-admission rules and Table T28 together. The Dadia, fictional wildfire and Irma rows have different units and are not pooled.
4. **Pages 29–30 and 48:** compare what the prototype illustrates with what would require a real human study. For an offline demo, extract the ZIP and open `prototype-rq5.html`; the five `viewer-*.html` files cover separate decisions.

The six chapter starts are **3, 4, 7, 22, 40 and 47**. References begin on page 49, the reproduction guide on page 51, and the final appendix on page 75. The Word file, PDF, checklist and offline reader are under `evidence-admissibility/`.

## Questions to settle in supervision

| Topic | Page(s) | What this edition supports | Decision or further evidence needed |
| --- | --- | --- | --- |
| RQ1: funding model and leakage | 9, 11, 22–23 | Frozen 91.01% is retrospective reconstruction; four gates used true held amounts. The $5.015M MAE is the historical research overlay, not a decision-time error estimate. | Keep the historical reconstruction distinct from target-blind forward comparisons. Require an independently ascertained cohort before promoting a model. |
| RQ2: physical and synthetic evidence | 21–22, 40, 46 | A matched printed area does not establish a linked vintage. Selective observation can reverse a fictional predictor ranking. The Irma source check adds no signed obligation. | Review the requirements for source edition, target quantity and observation clock before claiming transfer. Treat physical skill and financing as separate endpoints. |
| RQ3: rare funding and uncertainty | 23, 25, 27–28 | Equal review workload found 11/13 in the same examined data. Nominal-90% nested residual intervals covered 0/9 in the upper group; the matched CQR count is 7/9. The fixed 20× amount comparison is exploratory and sensitive to the largest episode. | Decide how the thesis will report workload, finite interval issuance, coverage and width. Signed targets at a comparable maturity cutoff are still needed. |
| RQ4: allocation and humanitarian logistics | 29, 47–48 | Feasibility and service trade-offs are verified under modeled constraints. Fiscal obligations are not a needs label and simulated delivery is not observed fulfillment. | Review which service objectives to emphasize; seek comparable request, inventory, route and fulfillment evidence for any field claim. |
| RQ5: prototype and study design | 30, 46, 48 | Offline browsing and scripted comparisons show what the software does. No human-only, AI-only or hybrid human effect was measured. | Confirm scope of the future participant study, including institutional approval, independent arms, comparable information and advice isolation. |

The supervisor can review the scientific work now. Formal submission still depends on the current university template, registered author name and title, supervisor details, and applicable declarations and AI-disclosure requirements.

## What can be reproduced

- **Read or present offline:** PDF and editable Word, plus the HTML reader and fictional demos. No live service or participant data is required to inspect these.
- **Reproduce Table T28:** the notebook directory contains both `T28.ipynb` and `T28.executed.ipynb`, requirements and reproduction notes. The reference root is the extracted archive's `evidence/` folder. From the extracted root, the scoped command is `bash evidence-admissibility/replay.sh "$PWD" /path/to/new-work-directory` with a work directory that does not already exist. This rebuilds the scoped source and checks notebook outputs, not the full historical model training.
- **Confirm these locators:** `python -I verify.py '/path/to/Thesis Evidence Admissibility Revision.zip'` uses Poppler's PDF text extraction. It checks the exact ZIP and Word/PDF hashes, 17 artifact paths and 28 anchors on 20 distinct PDF pages. [Anchors](ANCHORS.tsv) and [artifact paths](ARTIFACTS.txt) are available separately.
