# Optional advice uptake and missing finals can reverse a three-arm comparison

This exact fictional test separates the effect of **being offered optional advice** from an association with **accepting advice**. The six equally weighted matched scenarios use stipulated utility scores. The AI-only numbers stand in for a separately run, equally resourced policy, not for the hybrid suggestions or actual model outputs. No human, recruitment, field operation or trial data were involved.

| Comparison | Complete matched scenarios only | All assigned scenarios: attainable contrast |
| --- | ---: | ---: |
| Hybrid minus human-only | +3.75 points | −16.67 to +16.67 |
| Hybrid minus AI-only | 0.00 points | −21.17 to +12.17 |
| Accepted minus declined within hybrid (noncausal) | +5.00 points among observed finals | −30.00 to +36.67 |

The first two complete-case entries compare only the same four scenarios. Two hybrid outcomes are missing, one from each uptake group. The observed hybrid scores sum to 240; the fixed human-only and AI-only totals are 340 and 367 across all six scenarios. If missing scores sum to `s`, all-assigned contrasts are `(s − 100)/6` and `(s − 127)/6`. Three different strict rankings and two ties are compatible with the observed rows. The 10,201 enumerated completions are feasible possibilities, not estimated probabilities.

If a trustworthy aggregate established that the two missing scores summed to 100, it would fix the assigned-arm comparisons: hybrid would tie human-only and trail AI-only by 4.5 points. It would **not** resolve the accept-versus-decline contrast: the entire −30 to +36.67 point range remains because the same total can be distributed differently. Even complete uptake-group outcomes would not, by themselves, establish a causal effect of acceptance.

## Implication for a future approved comparison

Compare assigned offer versus assigned no offer across all assigned sessions under matched time, interface, scenario and initial resources. Run AI-only independently on its own stock and fixed policy, not on the hybrid trajectory. Preserve assignment, advice shown, uptake and final scoring as separate fields. Record a confirmed no-action outcome separately from a missing final or technical dropout, and report missing counts and bounded sensitivity by arm and scenario. Do not give an unobserved final a zero score by default. This fixture does not estimate a trial effect, establish a sample size, or replace consent and institutional review.

Run `python -I -B run.py && python -I -B verify.py && sha256sum -c SHA256SUMS`. Independent verification derives interval endpoints and ranking counts from attainable score totals rather than looping over all score pairs. Two runs produced identical outputs. [Protocol locked before scoring](https://github.com/leonmarienga/ML-thesis/commit/60fd7fa3fdf7053c107886fc157d0b9a8623161a). No historical funding records, FY2025 outcomes or Track A inputs changed.
