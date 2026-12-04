# Offline computed allocation policy explorer

Download and open [policy-explorer.html](policy-explorer.html) directly. The page presents two computed allocation policies and separates visible information before dispatch from the realized arrival fractions used to evaluate service afterward. The original [scripted unaided and hybrid trajectory replay](../rq5_trajectory_viewer/REPORT.md) remains unchanged and uses different fictional cases. Do not compare scores across the two as if they were experimental arms.

1. With **Wider east arrival band / RED**, the point policy sends two units west and three east, and the interval policy sends one west and four east. Choose **Lower arrivals** to see least-zone coverage change from 9.375% (point) to 12.5% (interval).
2. Switch to midpoint or upper arrivals. The forecasts and dispatches remain fixed, but the realized scores move. The stress option changes the outcome only; it is not a planning input or a probability estimate.
3. At **BLUE**, the east route cannot be used. Both plans deliver west, but the least-zone score is zero because east still has positive need. The page drops the RED-only blackout and falls back to the midpoint on that switch. At **GREEN**, both policies have spent their stock.
4. Change to the **Null control** to see the policies agree. **Select receipt text** selects a read-only JSON record of what is shown, including the exact fractions and source checkpoint.

The view uses the previously and independently checked [model-free policy experiment](https://github.com/leonmarienga/ML-thesis/tree/1283610c7ed0be16c99cacfe21870dc9da510501/research/followup_20261128/rq5_blind_policy). It groups repeated path observations by packet and realized arrival level only after verifying the same plan and the same score whenever those observations repeat. The host page has no ingestion, network access, dispatch control, external resources, storage, participant data or new scoring formula. It has not been deployed. It is an add-on to the prototype, not a replacement of the sealed review bundle.

## Build and check

Use a checkout containing the pinned inputs in the sibling `rq5_blind_policy` directory, or download the four exact blobs listed in `build.py`. Python 3.12 standard library is sufficient to build. An altered archived receipt must be refused before output. Browser checks read the uncompressed source receipts directly, not the generated fixture.

```sh
sha256sum -c SHA256SUMS
python -B -I build.py ../rq5_blind_policy regenerated.html regenerated.json
cmp regenerated.html policy-explorer.html
cmp regenerated.json FIXTURE.json
# Set CHROMIUM_PATH to Chromium and PLAYWRIGHT_MODULE to Playwright Core.
node check_browser.cjs "$PWD/policy-explorer.html" ../rq5_blind_policy | cmp - BROWSER.json
```

All 60 fixture-state/view combinations and 120 displayed policy cards matched the archived receipts in the tested Chromium version at 1180, 390 and 320 px. Browser checks covered exact receipt data, keyboard access and selection, no horizontal overflow, RED-only stress fallback, and no nonlocal requests or JavaScript errors. This is not cross-browser or screen-reader certification. For real comparative human evaluation a common frozen case bank, prospective consent and EUL approvals, access rules and actual participants are still needed. No funds, FY2025 outcomes, frozen baseline files or participant records were used.
