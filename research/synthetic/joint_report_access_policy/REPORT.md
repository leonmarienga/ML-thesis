# Protecting the missing-request group does not improve the full policy guarantee

**Exact fictional allocation analysis.** We evaluated all 125 deterministic mappings of dispatch quantity to the three observable states: missing B request, reported need 3, or reported need 5. At each of three fixed weights we used the same 11 joint request–access laws from the [parent stress test](../report_access_dependence/REPORT.md). All laws share request and access marginals; only their dependence changes. Policies never observe realized route status or the true value of an unreported need. All 4,125 policy–law scores and 15 policy summaries were reproduced by a separate exact integer implementation.

At the primary weight (one-half), nominal independence, maximin expected utility and minimax regret select the **same unique mapping: (2,2,2)**. Its expected minimum coverage is 2/5 and useful volume 7/2 crates at every tested law, giving **2.150 worst overall utility**. It ignores request visibility and reported demand at this weight, so reallocating access between reporting strata cannot lower its value. Nominal optimality at the independence law also gives a ceiling on any fixed policy's worst overall utility, and this mapping attains it. Minimax regret is **7/120** for this mapping; its regret is zero at the nominal law but positive at the endpoints.

The original missing-group safeguard, **(1,2,2)**, raises the worst missing-group utility from 53/30 to 113/60 (+7/60). But its overall guarantee drops to 121/60, a reduction of 2/15, and its worst regret rises from 7/120 to 23/120. It beats the nominal mapping in four laws and never improves the expected minimum-coverage metric. It is also the simple overflow baseline in this fixture. At weight one-quarter all three optimization objectives again select (2,2,2). At weight one, nominal utility has two tied best mappings. The prespecified lexicographic choice, (1,1,1), is the only deterministic maximin and minimax-regret winner. No new deterministic policy improved on the prespecified nominal tie rule at any tested weight.

The extrema are exact over the whole dependence interval, not just the logged grid: each mapping is affine in the common joint probability, and the per-law oracle envelope minus a fixed mapping is convex. This oracle uses the true law for evaluation only, not realized route access. The finding is limited to one dispatch, known fictional marginals and demand support, and the specified deterministic policy class and weighted objectives. It does not deny that a subgroup service floor might be an explicit ethical requirement in a different design. No randomized policy, field effectiveness, uncertainty calibration, historical funding, frozen Track A or FY2025 outcomes were analyzed. No promotion or sealed archive update.

## Reproduce

```sh
sha256sum -c SHA256SUMS
xz -dc POLICIES.tsv.xz > expected.tsv
cp SUMMARY.tsv expected_summary.tsv
python -I -S -B run.py
cmp expected.tsv POLICIES.tsv
cmp expected_summary.tsv SUMMARY.tsv
node verify.cjs | cmp - CHECK.json
```

See [design](DESIGN.md), [all policy–law scores](POLICIES.tsv.xz), [summary](SUMMARY.tsv), and [verification receipt](CHECK.json). A deliberately incorrect policy key in the first row was rejected.
