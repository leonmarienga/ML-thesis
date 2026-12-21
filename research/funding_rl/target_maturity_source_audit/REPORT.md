# Archived target-blind router: training-label maturity audit

**Status:** exact source inspected and fictional sensitivity check executed. No historical row data, protected cases, refits or new accuracy results.

The v1 replacement blocks direct held-label access; nothing in this audit overturns that result. The inspected source is Python blob `8020568e8b104aeec48c225cff72cde98d67dda8`.

| Boundary | Source-verified behavior | What is still unidentified |
| --- | --- | --- |
| Training roster | [Split, lines 67–84](https://github.com/leonmarienga/ML-thesis/blob/d7059231e76b99df0b277fcc1b6da33b95e314e2/research/followup_20261128/target_blind_router_v1/target_blind_router.py#L67-L84) requires earlier FY, prior incident end (start if missing) and a different event group. | An incident end is not the time at which training outcomes existed. The historical label registry carries no financial edition or maturity timestamp in this function. |
| Fitting target | [Reader and fit, lines 53–64](https://github.com/leonmarienga/ML-thesis/blob/d7059231e76b99df0b277fcc1b6da33b95e314e2/research/followup_20261128/target_blind_router_v1/target_blind_router.py#L53-L64) and [130–142](https://github.com/leonmarienga/ML-thesis/blob/d7059231e76b99df0b277fcc1b6da33b95e314e2/research/followup_20261128/target_blind_router_v1/target_blind_router.py#L130-L142) read `actual_band` separately and select labels by train IDs. | No explicit check that the chosen historical target edition was available by the training origin; the code does not show any concrete late label entering training. |
| Held comparison | [Lines 169–198](https://github.com/leonmarienga/ML-thesis/blob/d7059231e76b99df0b277fcc1b6da33b95e314e2/research/followup_20261128/target_blind_router_v1/target_blind_router.py#L169-L198) mutate held labels, compare entire predictions and rosters; [lines 318–329](https://github.com/leonmarienga/ML-thesis/blob/d7059231e76b99df0b277fcc1b6da33b95e314e2/research/followup_20261128/target_blind_router_v1/target_blind_router.py#L318-L329) join reference outcomes only after predictions. | Changing held labels does not test whether earlier events' retrospective training targets were known at that origin. This is a separate temporal question. |

## Fictional cutoff sensitivity

All values and clocks are invented. The toy model issues an alert if the median training obligation is at least 50 million. The second policy keeps the same target definition but requires affirmative evidence that its exact edition was available strictly before the training origin. A missing timestamp is withheld; equality to the cutoff is also withheld under this fixture's conservative contract. Both comparators exclude the held episode and missing incident ends; this illustrative rule is not a reimplementation of v1's fallback. The eight rows and four clocks are not independent real episodes.

| Training origin | Event-date rule: available IDs / median | Maturity rule: available IDs / median |
| --- | --- | --- |
| 40 | ABCD / 57.5 | none / no prediction |
| 60 | ABCDFH / 62.5 | A / 20 |
| 80 | ABCDFH / 62.5 | ABFH / 62.5 |
| 100 | ABCDFH / 62.5 | ABDFH / 55 |

At origin 60, changing only fictional case C's unverified final amount can reverse the event-date rule's alert, while the maturity rule is invariant. This is an existence counterexample, not a measured bias, a new model, or a retrofit to the old results. Run `node research/funding_rl/target_maturity_source_audit/fixture.mjs`; the fixed cases were executed in hosted JavaScript and checked against the arithmetic table.

**Next validation gate:** lock a financial target and maturity horizon before opening outcomes; record financial edition identity, relevant action and revision timestamps, source availability by training origin, and later audit evidence supporting that historical clock. Unknown availability is not evidence of late availability or a reason to invent an interim value. Replacing a mature target with an early provisional target changes the estimand. Report eligibility and effective episode counts by fold and band, and keep estimates from the common roster separate from a full-record retrospective comparison. Until an approved prospective or historically versioned ledger exists, retain v1 as the documented retrospective time-split experiment. Frozen Track A, the 143 FY2025 outcomes and the sealed supervisor package are unchanged.
