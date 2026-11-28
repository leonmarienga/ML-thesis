# Optional manuscript follow-up: wildfire staffing

This is a separately versioned **manuscript source update**, not a replacement for the fixed supervisor-review handoff or an institutional submission. It adds the validated administrative staffing endpoint to the Methods, Results, Discussion and Appendix A; adds Table T12 and one peer-reviewed citation; and leaves the original conclusion, other claims and reviewer software untouched. The added results were reproduced from the pinned public numerical artifacts rather than copied manually. The PDF/Word follow-up edition is not built or released here.

**Reading boundary.** The damped trend passed the prespecified reduction criterion on both disjoint, later seasons among evaluable archived reports. Follow-up pagination reduced the 2022 gain to 6.00%; on the additional cases alone the challenger was worse. Reported assigned personnel do not measure need, welfare, disaster losses, fulfillment or federal obligations. Nominal issue times are not proof of first public availability. The result is kept separate from the funding, humanitarian allocation and real-participant claims.

## Build and verification

The checked-in [manifest](manifest.json) pins the exact base manuscript, results, and final Markdown hash. Download the four inputs using their immutable commit links (raw file content); keep the original supervisor source and its assets for any later formatted edition. The added links use immutable commits and do not depend on the output directory. Existing relative links still refer to the frozen manuscript's original directory layout. With a fresh output path:

```bash
python -I -S build.py THESIS.md discovery.json held.json sensitivity.json fresh
cmp manifest.json fresh/manifest.json
sha256sum fresh/THESIS_FOLLOWUP.md
```

The builder checks every input hash, requires exactly one of each editorial anchor, emits six insertions, and verifies that removing those insertions recovers the original manuscript exactly. It refuses to overwrite a prior directory. The scoring and verification code, compressed matched panel and source ledger are stored in the [later-season software evidence](https://github.com/leonmarienga/ML-thesis/tree/c48eb035ba31e79234f57a76d53d5765cf23b50c/research/followup_20261128/wildfire_imsr_validation). The [separate pagination replication](https://github.com/leonmarienga/ML-thesis/tree/f381ddc33071aa26dbf253be09429fa088c7374a/research/followup_20261128/wildfire_imsr_page_sensitivity) is reproducible without rerunning the whole thesis. No reserved outcomes are required.
