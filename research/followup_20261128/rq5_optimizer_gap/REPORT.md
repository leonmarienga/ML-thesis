# Batch 14 optimizer: exact small-case verification and integer decision gap

**Status: independently checked fixture, not a new policy, deployment or study result.** The prior [scorer crosswalk](../rq5_score_parity/REPORT.md) checked the validity and scoring of supplied plans, but did not run the optimizer. Here the original static max-min solver runs from scratch on four fictional dispatch cases. There are no model inputs, disaster records, participant records or FY2025 outcomes.

## Method

Execute the archived [Batch 14 solver](https://github.com/leonmarienga/ML-thesis/blob/b0b6edb229d112dd6d11896a512bf1112414e4f6/analysis/thesis_transport_pareto.py) definitions for proportional baseline, LP constraints/bounds, solve, dispatch and feasibility checking, after validating the exact Git blob. Embed a single unit-weight, unit-volume item in the original commodity layout and supply two fictional zones, each with demand 2. Use zero mandatory proportional floor. This isolates stock, handling, route closure and a fractional arrival clock without running the historical scenario generator. The archived tie-break can use up to 1e-8 of minimum-coverage slack; comparison allows only that existing slack plus 1e-9, not a change to the archived verifier.

A separate rational oracle gives a certificate: a common fraction t in each optimizer-eligible zone requires at least t times its demand divided by its arrival fraction to be dispatched there. Both the stock/handling bound and all local route caps therefore bound t; allocating exactly those loads attains their minimum. Exhaustive search over the separate integer feasible set ranks plans by minimum across all positive-demand zones, then total delivered, then lexicographically smallest shipment among ties. The integer plan and tie-break are diagnostic, not a retrospective change to Batch 14 or a prospective protocol decision.

| Fictional case | Continuous max-min, optimizer denominator | Continuous minimum, all positive demand | Integer minimum, all positive demand | Integer plan after diagnostic tie-break |
|---|---:|---:|---:|---|
| Three units, both routes open | 3/4 | 3/4 | 1/2 | (1, 2), tied with (2, 1) |
| Three units, first zone half-arrival | 1/2 | 1/2 | 1/2 | (2, 1) |
| Handling limits shipment to two | 1/2 | 1/2 | 1/2 | (1, 1) |
| First route closed | 1 | 0 | 0 | (0, 2) |

All 26 integer feasible plans are counted across four cases. The 25 percentage-point continuous/integer gap in the odd-stock case is a mathematical counterexample to direct parity, not an empirical effect size. Rounding the exact continuous balance (1.5, 1.5) to nearest even ships four when stock is three. Flooring ships only two, leaving one unused even though a three-unit plan shares the best integer minimum. In the closure case the archived objective optimizes the remaining eligible zone, but the reporting denominator must still include the inaccessible zone's positive demand. Do not interpret a high optimizer value as high all-need coverage.

## Reproduce

From this directory, with CPython 3.12.14, NumPy 2.3.5 and SciPy 1.17.0:

```bash
sha256sum -c SHA256SUMS
set -o pipefail
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -I -B check.py \
  ../rq5_score_parity/sources/thesis_transport_pareto.py | cmp - checks.json
```

Two separate empty working environments, with only the check and solver source copied to a temporary directory, produced byte-identical receipts. A modified source failed the blob check. A third execution using a new no-system-site-packages virtual environment, installed without dependency resolution or network from the two locally available wheels listed in `clean-wheel-sha256.txt`, reproduced every fixture value under NumPy 2.5.5/SciPy 1.18.1; see `clean-wheel-checks.json`. These are clean microcase solves, not a clean end-to-end rebuild of the full simulation, sequential recourse, prototype or model training.

## Implication for supervisor review

Keep the archived continuous simulation and its claims unchanged. For a future human/AI comparison, lock shared integer dispatch units, arrival, positive-demand denominator and tie handling, or explicitly make all arms use the same continuous quantity precision. Do not round the AI output as a workaround. Verify the final common app/scorer entry point, retain separate statuses for missing or withdrawn plans, and secure the appropriate approval before participant use.
