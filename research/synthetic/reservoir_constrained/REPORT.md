# RQ2: physical constraints help only when the model and its water budget fit

A new [locked fictional experiment](PROTOCOL.md) compared unconstrained regression, the same regression with a causal nonnegative water-budget projection, a fixed synthetic coefficient prior, and two constrained release models. Ten repeat seeds, each with four local training episodes per mechanism, were tested on 48 nominal and 48 shifted pulses per mechanism. The shifted pulses have larger amplitudes and initial storage. No real discharge, future forecast data, funding data, or FY2025 outcomes were used. This is not independent field validation.

## Method and reproducibility

The constrained candidates maintain observable stock `S`, add ex-ante scenario inflow `r`, and predict outflow `q = (S+r) × min(0.90, a+b(S+r))`; remaining stock is `S+r-q`. The linear case fixes `b=0`. The rate grid is 0.05 to 0.75 in increments of 0.05, and the nonnegative slope grid is 0 to 0.20 in increments of 0.025, chosen by local training MAE plus `0.05b`. The release projection instead caps the local ridge output at that hour's remaining stock, preserving the ridge fit. It cannot use future actual outcomes. The source prior and all comparators used only their assigned source/training labels; held metrics used latent generated discharge.

| Truth mechanism and held forcing | Local ridge | Projected ridge | Fixed prior | Constrained linear | Constrained storage-aware |
| --- | ---: | ---: | ---: | ---: | ---: |
| Linear, nominal | 0.04709 | 0.04698 | 0.00921 | 0.00350 | 0.00629 |
| Linear, shifted | 0.08500 | 0.08451 | 0.01769 | 0.00700 | 0.01599 |
| Saturating, nominal | 0.05906 | 0.05871 | 0.06871 | 0.04850 | 0.02424 |
| Saturating, shifted | 0.15055 | 0.14937 | 0.21717 | 0.12397 | 0.05504 |
| Two stores, nominal | 0.05159 | 0.05137 | 0.05394 | 0.09597 | 0.09336 |
| Two stores, shifted | 0.12257 | 0.12194 | 0.09261 | 0.17108 | 0.16293 |
| Unmetered inflow, nominal | 0.19831 | 0.50163 | 0.30203 | 0.52344 | 0.52680 |
| Unmetered inflow, shifted | 0.45870 | 0.63619 | 0.24353 | 0.52967 | 0.56121 |

Entries are mean absolute trajectory errors in normalized water units. The exact linear regime intentionally fits a candidate model and is a positive control. The nonlinear generator is a rational saturating function, not the fitted clipped-linear rule. Storage-aware fitting beat local ridge in all ten repeats of both saturating scenarios and lost all ten in both two-store scenarios. Projected ridge removed all observed overdraw (even the small closed-system violations) but changed closed-system mean MAE only slightly. With unmetered side inflow it was worse on average in both scenarios. The unmetered shifted prior had smaller tracking error while exceeding the observable budget in all 480 held episodes; this is not a physically deployable result.

**Analytical check.** Let `W = S₀ + Σrₜ` be measured total water and `Y = Σyₜ` the true discharge over `H` steps. For any constrained prediction `P = Σqₜ ≤ W`, the episode trajectory MAE is at least `max(0, Y-W)/H`, by the triangle inequality. This lower bound averaged 0.46592 and 0.43203 in the nominal and shifted unmetered cells. Independent verification checked the inequality in all constrained runs. Truth exceeds the observable budget at some time in all of those fictional episodes, even though it balances with the unobserved input included. A nominal constraint cannot fix the missing physical input.

`python run.py` regenerates `repeats.csv`; `python verify.py | cmp - summary.json` checks all 400 methodology-by-repeat rows and fitted rate/slope selections via augmented least squares, scalar routing and direct time-index scoring. The largest absolute rounded metric difference was 5e-13. A fresh source-only directory reproduced both files byte-for-byte on the tested Linux host (Python 3.12.14, NumPy 2.3.5, single BLAS thread). Both implementations share the defined scenario generator, so this is not independent data.

## Use in the thesis

A physically compatible inductive bias can help with sparse local labels, but conservation alone can leave error unchanged or make it worse, and a closed-storage assumption fails when relevant flux is absent from the inputs. Reject both universal transfer and universal projection. Before a field comparison, check whether the control volume has measured or bounded side inflows, whether rainfall and initial state were actually available, and whether gauge/runoff timing is compatible. A two-store, uncertainty-aware candidate remains exploratory rather than promoted. This separately checkpointed result is not included in the 44-page supervisor-review ZIP.
