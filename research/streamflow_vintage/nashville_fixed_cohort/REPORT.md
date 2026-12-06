# Fixed-calendar Nashville panel: warning archive frozen before gauge retrieval

**All prescribed query periods were returned and the warning-side candidate roster is frozen.** Design and initial roster are recorded [before collection](https://github.com/leonmarienga/ML-thesis/blob/f122a5a7eebf8229509e05ec5665e8bb77572b60/research/streamflow_vintage/nashville_fixed_cohort/DESIGN.md). January–March 2022 is a fixed site-season; no gauge values, staff impact reports or weather outcomes were queried before this checkpoint. The March 2021 positive discovery case is excluded.

The [IEM text archive](https://mesonet.agron.iastate.edu/nws/text.php) responses cover all 4,512 planned product-hours: two OHX product families over 94 days including padding. One weekly FLS response hit the 100-entry cap. It was excluded from the counts and replaced with seven nonoverlapping daily queries. The final 34 uncapped responses returned 405 distinct member identities (no repeated filename-payload identity; this is not a claim about all dissemination). Preserve empty ZIPs as returned queries, not proof no bulletin was originally issued. A failed request on an earlier pass was retried and recovered; no time interval was changed after collection began. Query timestamps and exact original response hashes are in [ARCHIVE.tsv](ARCHIVE.tsv), including the capped parent. No trailing-edge member was observed from this set; this does not certify provider inclusivity or absence of midnight products.

Ten exact entries match a Nashville NAST1 H-VTEC line, and all ten header stamps match the archive-stamped UTC minutes. The February 23–28 matches are ten editions of **one flood advisory**, KOHX FL.Y 0048: one NEW, two EXT, six CON and one CAN. No matching KOHX FL.W appeared in these captured responses. All ten Nashville H-VTEC onset/crest/end fields are unspecified. These are not numeric flood forecasts. Do not substitute observed stage for missing forecast fields, equate an advisory to a warning, or count ten independent cases. No gauge comparison, decision-time receipt, warning performance estimate or field validation was possible at this step.

## Reproduction

The [matched member ZIP](NAST1_MEMBERS.zip) contains exact bytes named by full digest. [WARNING_CHECK.json](WARNING_CHECK.json) and [SELECTED_CHECK.json](SELECTED_CHECK.json) store full archive and separate selected-member replays. From the exact retrieved responses under the corresponding local partition names (larger unrelated WFO products not duplicated on the branch):

```sh
python -B -I -S verify_iem.py CAPTURES ARCHIVE_STATE.jsonl | cmp - WARNING_CHECK.json
python -B -I -S export_iem.py CAPTURES ARCHIVE_STATE.jsonl rebuilt.zip rebuilt.tsv | cmp - EXPORT_CHECK.json
cmp rebuilt.zip NAST1_MEMBERS.zip
cmp rebuilt.tsv ARCHIVE.tsv
python -B -I -S verify_selected.py WARNING_CHECK.json NAST1_MEMBERS.zip | cmp - SELECTED_CHECK.json
```

Two deterministic exports matched. The selected replay was rerun in a clean directory from the Git-tracked evidence only. The broader archive replay checks original hashes and requires those exact inputs; a repeated upstream query can change wrapper metadata and is not guaranteed to reproduce the original ZIP bytes. [Stage retrieval and admission](STAGE_GATE.md) is next and must use the entire predeclared calendar, not just the advisory days. No change to Track A, reserved FY2025 outcomes, or the sealed supervisor-review edition.
