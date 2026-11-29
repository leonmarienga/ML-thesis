# Simulated request undercount can overstate the service floor
**Scope:** a sensitivity analysis on the *same* 48 synthetic Batch 14 worlds. It does not establish empirical reporting loss, public preferences, humanitarian effectiveness, participant behavior or a new valid funding feature. [IPC guidance on limited access](https://www.ipcinfo.org/ipc-manual-interactive/ipc-acute-food-insecurity-protocols/ipc-classification-in-areas-with-limited-or-no-humanitarian-access-special-additional-protocols/en/) motivates distinguishing sparse observations from underlying need, but provides neither the percentages nor the mechanism used here.

## Design and controls
The [locked protocol](https://github.com/leonmarienga/ML-thesis/commit/dbe05b0a469d465c6d5e91c25dd60ae8e2985253) perturbs only visible demand on an equal-loss design. At each stage, the uniform mechanism removes the same share from every cell. The access mechanism weights loss towards lower absolute current route capacities, sharing mean rank for ties. A cap and calibration keep the total missing exactly equal to the uniform mechanism within the stage. Stock, route capacities, transit losses, information timing, recourse branches and unchanged optimizer are from the pinned Batch 14 code. Planning branches have separately masked expected requests; they do not debit actual stock. The evaluator alone owns true simulated need. No rounding to whole households or real logistics units is implied.

Applying both denominators to the same dispatch reproduces the locked toy reversal: (7,3) outranks (6,4) when reported needs are (10,4), 70% versus 60%; with true needs (10,10), it loses, 30% versus 40%. The full-reporting control matched all 480 frozen world-policy scores across six fields, max absolute discrepancy < 5e-12. Total loss parity and stock/flow checks passed. Stage-2 closures stay in the full denominator; in this fixture every positive-demand zone remained reachable in at least one stage, so the all-zone and reachable-zone floors coincide. No fully inaccessible whole-period contrast can be claimed.

## Primary comparison
Unchanged max-min at floor 0, mean over 48 matched worlds. Coverage is percentage of requests served for each endpoint; the right-most column deliberately uses the incomplete denominator.

| Visible requests | Latent overall | Latent high-vulnerability | Latent least-served | Reported least-served |
| --- | ---: | ---: | ---: | ---: |
| Full | 48.14% | 48.41% | 40.30% | 40.30% |
| 25% uniform undercount | 45.25% | 45.61% | 38.21% | 50.95% |
| 25% access-concentrated undercount | 45.48% | 41.70% | 25.39% | 51.30% |


With equal missing simulated requests, the access-concentrated minus uniform difference in latent floor was **−12.82 percentage points** (paired descriptive 95% scenario bootstrap −15.35 to −10.33), while overall coverage changed +0.23 and vulnerability coverage −3.91 points. The reported denominator suggested a +0.35 point floor advantage, masking the decline. By fixed road regime, latent floor differences were −22.46 for normal (15 worlds), −13.22 for delay (18) and −2.69 for closure (15). These subgroup means are consequences of this generator, not independent road-case evidence. Closure worlds already had much tighter feasible service. The bootstrap is conditional on the sampled scenario design.

Across the ten policy/floor settings, access-concentrated undercount produced 37, 108 and 253 strictly reversed pairs at 10%, 25% and 40% loss (2,160 pairs per level, not independent trials). Full and uniform reporting had no reversals; uniform scaling of a common denominator preserves order for the same dispatch comparison up to ties. All ties, other policies and both denominators remain available in the reproducible case output. Do not turn this into a preferred real policy. It supports a display distinction between a coverage estimate conditional on reported requests and an unresolved evidence gap in low-access zones.

## Reproduce
Use a clean checkout of the [frozen Batch 14 commit](https://github.com/leonmarienga/ML-thesis/tree/b0b6edb229d112dd6d11896a512bf1112414e4f6) and its research environment. This run used Python 3.12 and SciPy 1.18.1. The runner rejects mismatched hashes for both source modules and frozen control tables. It does not fit, rerun or need the historical funding code.

    MPLCONFIGDIR=/tmp/undercount-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py /path/to/frozen-checkout rebuilt
    python verify.py rebuilt
    (cd rebuilt && sha256sum -c ../output-sha256.txt)

All five output tables were byte-identical in two executions and an independent case-table pass verified severity balance, the primary summary and all 15,120 pair counts. This branch tracks summary/stratum tables and exact hashes for regenerating the complete 3,360 rows. No changes to existing research or review package.
