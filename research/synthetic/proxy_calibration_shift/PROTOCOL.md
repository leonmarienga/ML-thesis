# RQ3 pre-score design: when a predecision proxy ceases to define stable calibration strata

Separate this synthetic study from the earlier unequal-multiplicity experiment: every independently drawn episode supplies one continuous held residual, no repeated declaration rows. The predictor itself is fixed and residual units are anonymous; no authentic disaster data or funding outcomes. Ask if calibrating by a predecision severity proxy is robust to a higher share of genuinely severe episodes, and whether a pooled fallback for sparse proxy support restores coverage.

## Fixed laws, sample sizes and rules

Let S be latent severity, ordinary 0 or severe 1. Conditional on S, the episode residual is uniform on [0,1] or [2,3], respectively, both in the historical and later populations. Let Z be a binary predecision proxy, independent of residual within S. Base prevalence P(S=1)=1/10. The accurate proxy has false-positive and false-negative rates 0; the noisy proxy uses 1/10 each. Within each calibration design sample 19 independent episodes from Z=0 and either 9 or 4 independently from Z=1. This is a fixed stratified sample, not an IID pooled population. The separate test episode is independent, and the proxy, not true severity, selects its interval.

Fixed test rows (calibration-proxy mode, deployment prevalence, deployment FPR, deployment FNR):
1. exact, 1/10, 0, 0
2. exact, 1/2, 0, 0
3. noisy, 1/10, 1/10, 1/10
4. noisy, 1/2, 1/10, 1/10
5. noisy, 1/2, 1/10, 2/5.

Use the ceiling of 0.9(n+1) as the upper rank. Compare: **pool** uses that rank over all same-design calibration episodes and ignores Z; **stratify** uses the same rank with scores in the observed Z stratum, abstaining if rank exceeds n; **fallback** uses stratify but issues the pooled upper threshold for a test episode if its stratum cannot supply a finite rank. Pool is a descriptive baseline and fallback, not a finite-sample guarantee under stratified sampling or shift. An honest no-issue leaves no finite interval; do not count this as coverage or as a zero-width interval.

## Prelocked estimands and checks

For each of 5 deployments × 2 support sizes × 3 policies, report exact issuance and issued-and-covered over all test episodes, issued-only coverage and mean issued upper padding, and those same measures within truly severe episodes. Conditional on the calibration severity counts, both disjoint bands' order statistics have exact means; integrate over the independent count law and test proxy/true-class law. An independent checker integrates the finite score rank CDF using Bernoulli probability polynomials instead of conditioning on latent calibration counts. Verify exact equality for all metrics, and analytical 90% issued-only coverage within both true groups when exact Z and both strata have 9 or more episodes (the Z=0 count is 19), regardless of prevalence. For exact Z with four positive calibration episodes, verify severe issuance is zero for stratify and severe issued-only coverage is undefined.

Primary comparisons are coverage and padding change from same to shifted mix under exact versus noisy Z (9 positive episodes), and all-episode/issued-only tradeoffs under abstention versus fallback at four. Keep all scenarios, including degradation; no thresholds or noise tuned after scoring. No pooling claim for other populations, no operational warning decision, no model promotion. Relate the distinction between observed-covariate prevalence shift and changed response law at the same observed covariate to the assumptions in Tibshirani et al. (2019); this is not their density-ratio-weighted method.
