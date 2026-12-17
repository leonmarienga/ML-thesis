### 4.38 Catastrophic screening and classification do not fail in the same way

Across the same 376 examined declarations, one was in Band 5 and three were in Band 6. Exact Band 5 recall was 0/1 in every arm. Band 6 recall was 0/3 for real-only training and for synthetic swaps, and 1/3 for matched exact repeats. The $500M+ average precision was 0.251, 0.133 and 0.420 respectively. That ordering is not validated on an independent cohort.

| Fixed 40-slot review task | True positives out of cases | Precision at this workload | Change in review list under swaps vs real-only |
| --- | ---: | ---: | ---: |
| USD 200M or more | 4/4 for each arm | 4/40 (10%) | 7 replacements |
| USD 500M or more | 3/3 for each arm | 3/40 (7.5%) | 6 replacements |

At 22 review slots for the USD 200M threshold the respective catches were 3, 2 and 3 for real-only, repeats and swaps. At 13 slots for USD 500M they were 2, 3 and 2. These sensitivity examples show why a fixed workload is part of any screening claim and cannot be chosen to maximize apparent performance. [Pinned scores and original comparison](https://github.com/leonmarienga/ML-thesis/blob/bcad4b11ec057a232aba0a224a39e4c76a01ec4f/research/funding_rl/tail_state_season_swap/REPORT.md).

In the separate [upper-limit analysis](https://github.com/leonmarienga/ML-thesis/blob/140b7366b4c6a47c24e91ab9b44387db0c382202/research/funding_rl/upper_episode_calibration/REPORT.md), the four raw/scaled declaration/episode arms covered 279–283 of 308 eligible held declarations, but none covered any of nine at or above USD 50M. This comparison begins in FY2020 to permit earlier archived residuals; its denominator does not match the 376-case screen.

In the [synthetic allocation stress test](https://github.com/leonmarienga/ML-thesis/blob/39acf689415a86ae24a20e4d2ef08b280345036a/research/synthetic/rq4_weight_robustness/REPORT.md), after a 25% in-horizon yield shock the efficiency solution led max-min on overall coverage by 0.687 percentage points at equal weights. Allowing any case to receive twice its original weight permitted a worst margin of −0.008 points; preserving regime shares gave +0.118 points under the same cap. The result uses fixed plans, common case weights, and 48 existing artificial worlds. It gives no estimate of the mix or frequency of real disruptions.

