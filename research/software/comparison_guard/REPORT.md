# OpenFEMA prototype comparison guard

This Node prototype component controls comparisons of approved, aggregate archive rows. It pins three input JSON blobs to one repository checkpoint and exposes a fixed list of row IDs. It neither imports nor checks a user-uploaded CSV: unregistered rows are refused comparison and must stay in a separate unverified panel if later displayed by a UI. Do not accept a user-supplied claim of equivalence as a new registry entry. The module can serve a future UI adapter, but does not change or publish a website, expose an API, retrain a model, run a live validation, or touch FY2025.

## Read a result

- Matched ranking is restricted to the same registered study, cohort, metric, evaluation and information definition; the same number of observations or shared fiscal years is not proof that different study protocols or model rows can be ranked together. The matched band-count dollar panel preserves source precision and separates pooled from actual-≥$50M dollar MAE; its fixed-six arm is not frozen Track A. Missing metrics remain missing, including R² in that panel.
- Use `timing` for a descriptive contrast among declaration metadata, declaration action-date proxy and +72-hour action-date proxy. Unlike a rank, it preserves requested order. Archived action dates do not establish public or decision-maker receipt. The raw argmax alert screen produces 45/44/23 reviews; the separate fixed review policy examines 40 declarations per arm across all fiscal-year batches, separately registered. Both use 13 qualifying declarations for recall; precision divides by actual alerts. Band 6 recall has denominator 3 here and is a different metric. No prospective improvement or passed research target is inferred.
- Use `workload-tradeoff` to display raw alert metrics from one study without sorting or claiming equal budgets. When no alerts were issued, precision is unavailable rather than zero. A row with missing metric is kept separate rather than partially ranked.
- The frozen 830/912 outcome-conditioned reference is preserved intact and displayed separately. Oracle, final-mission retrospective, nonchronological and unregistered/imported values cannot enter ranking. No historical case records are included in this component.

## Run from this directory

```sh
node --test guard.test.mjs
node guard.mjs rank mae_usd band-count:3 band-count:8
node guard.mjs timing alert50_recall quota:fixed_metadata_purged_forward quota:T72_action_proxy
node guard.mjs workload-tradeoff alert50_recall timing:fixed_metadata_purged_forward timing:T72_action_proxy
```

Run from the committed repository layout with the existing pinned aggregate files. Omit arguments to list registered rows and preserved historical reference. The test suite verifies input pinning, provenance, cohort/clock separation, archived baseline integrity, divergent workload semantics, undefined precision, absent metrics, and the standalone CLI. Browser rendering, uploaded data handling and deployment are out of scope.
