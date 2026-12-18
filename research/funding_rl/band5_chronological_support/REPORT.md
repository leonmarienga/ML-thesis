# Can the chronological archive furnish a second Band 5 test disaster?

**Yes for a labeled historical sensitivity analysis; no for the existing FY2019–24 test, and no as new independent evidence.** The newest first-held fiscal year with more than one eligible Band 5 declaration in this archive is FY2017. Starting there yields four, not two; selecting two of them after seeing their bands would discard evidence and turn a chronological cohort into a case selection.

The [pinned historical source](https://github.com/leonmarienga/ML-thesis/blob/ac0d631f2e130cd7020f1c6d249882afce198d74/research/results/hazards/cohort_features.csv) contains 971 archived rows. Removing 59 Biological records leaves 912. Restricting declaration dates to October 1, 2012 onward leaves 689, of which 313 are before FY2019 and 376 are FY2019–24. Five of the 689 are labeled Band 5 ($200M–$500M; code 4 in the zero-indexed input). This is a recount of already examined records, not collection or validation of funding labels.

| First held FY | All held declarations through 2024 | Held Band 5 | All first-fold training declarations | First-fold training Band 5 |
|---:|---:|---:|---:|---:|
| 2017 | 491 | 4 | 197 | 1 |
| 2018 | 431 | 1 | 233 | 1 |
| 2019 (existing) | 376 | 1 | 291 | 4 |
| 2022 | 208 | 0 | 469 | 4 |

The FY2017-start held Band 5 roster is DR-4332, DR-4337, DR-4340 and DR-4611; the first fold trains on DR-4085 as its only Band 5 case. Their archived group IDs are distinct within the held roster, but distinct IDs are not new proof of physical independence, episode-linkage completeness, or representativeness. First-fold training uses only earlier FYs, requires incident end (or start when end is missing) strictly before the earlier of the held fold's first incident start and declaration date, and excludes archived held-fold group IDs. The proposed earlier start does not improve evidence generally: it weakens first-fold rare-band training from four cases to one, also changing the held cohort and difficulty. The two positive case types most at risk of confusion in any future study are exact-band calls and broad threshold alerts; these are different endpoints. Neither duplicate declarations nor synthetic examples can create a second authentic independent test episode.

**Disposition:** Retain 0/1 where that is the reported exact-band result; do not change the primary split. A separate retrospective appendix could use every eligible FY2017–24 fold and an explicitly pooled or fallback model with identical comparisons on each fold, but that choice has already been informed by the historical counts. Do not claim it as confirmation. To strengthen the primary claim, obtain previously unexamined, independently reviewed positive episodes with comparable obligation definitions and authenticated dates; keep evaluation policies frozen before opening labels. No new fit, prediction, threshold selection, FY2025 access, or modification of Track A.

**Reproduction:** Save the pinned CSV as `cohort_features.csv`. Run `python -I audit.py cohort_features.csv > counts.csv`, then `python -I verify.py cohort_features.csv counts.csv`. The first script pins exact source bytes. Two builds matched and the independent SQLite calculation verified all 12 rows. [Full cutoff table](counts.csv).
