# Offline Nashville–Nyando evidence comparator

**Implemented and browser-tested.** Open [evidence.html](evidence.html) locally. Choose Nashville or Nyando, an illustrative UTC decision cutoff, and one of two modes:

- **Proven available by cutoff** requires a verified exact-minute receipt for the selected decision context with a nonempty evidence reference. Neither authentic fixture establishes such a receipt. Every tested actual cutoff therefore displays zero eligible cards and no recommendation. The absence of qualifying evidence is not a finding of zero need, zero funding or no warning. The gate's fixture checks equality at the cutoff as well as earlier and later times, wrong scope, invalid clocks and missing receipts. It does not itself authenticate reports or emit receipts.
- **Archival review** deliberately displays later findings. Nashville shows two authenticated archived product identities from one retrospectively selected event, the authored minute boundary, and independently observed stage from a later approved series. Observation, issue and receipt are separate clocks. Nyando retains the 15 typed records: alerts and non-activation dispositions, a separate earlier award, a funding announcement, operation accounts, reported reach and feedback. It distinguishes a funding decision from a financial amount and separates geography, accounting scope, assistance reach and need. It makes no aid recommendation.

This supplements the earlier Joplin authored-history viewer. It does not replace the offline dispatch demos or change the sealed review package. The data are in the local HTML; tabulation by mode is not security. No deployment, actual warning service, human study, new outcome data, protected outcomes or model promotion.

## Reproduction

Use exact pinned [Nashville RESULTS.json](https://github.com/leonmarienga/ML-thesis/blob/51e3ba75d49540938ccd4f73e07efc9071549b6b/research/streamflow_vintage/nashville_202103/RESULTS.json) and [Nyando records.json](https://github.com/leonmarienga/ML-thesis/blob/cf4904affad57874464873ef62b83de8fa1f0dd5/research/followup_20261128/nyando_funding_provenance/records.json) as positional inputs.

```sh
python -B -I -S build.py NASHVILLE_RESULTS_JSON NYANDO_RECORDS_JSON rebuilt.html | cmp - BUILD_SHA256.txt
cmp rebuilt.html evidence.html
CHROMIUM_PATH=/path/to/chromium PLAYWRIGHT_MODULE=/path/to/playwright-core node test.cjs rebuilt.html | cmp - CHECK.json
```

A fresh staging directory regenerated the exact HTML and same browser receipt. One added byte in either source refused to produce a page. Headless Chromium 158 checked 60 case/mode/cutoff states over 320, 390 and 1180 px, 12 pure gate fixtures, keyboard focus and expansion, exact typed values and independent warning-version visibility. No HTTP requests or page errors; supported browser matrix, institutional accessibility and participant use were not tested.
