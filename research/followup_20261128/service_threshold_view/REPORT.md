# RQ4 offline prototype: Basic and full delivery

Open `service-thresholds.html` from this folder in a browser. The file has no dependencies or network requests. This is a standalone component for a future supervisor-review edition, not a live deployment or a replacement for the delivered edition.

- Select route marginal probabilities and per-zone crate requirements.
- Change how often both routes succeed, within the sharp range given the marginals.
- Compare each zone's chance of meeting its requirement, the chance that both zones do, and the possible range for both across all feasible route dependence.
- Read expected unmet crates separately. It is unchanged by the recipient plan, and is measured against the full two-crate allocation per zone, not the selected thresholds.

At 80% and 70%, the basic case displays 80–100% for the balanced split vs 50–70% for either dedicated allocation. Selecting full service changes the split to 50–70%, not 80–100%. The mixed case shows the distinct recipient trade-off. Nothing here is a real route forecast, demand estimate, receipt, or prescription.

## Reproduce the browser checks
Fetch `research/synthetic/service_threshold_routing/results.csv` at `e5e6718532adfbefaf82764641254403d86f7fe4`. Its SHA-256 is `c1cbc0926de24004a18397ad22cd0e521e63a6fbbf57c3d90e444dada16b7019`. With Node, Playwright Core, and an installed Chromium run `node verify-browser.cjs service-thresholds.html results.csv`; set `PLAYWRIGHT_MODULE` if Playwright Core is not on the standard module path and `CHROMIUM_PATH` if using a local browser binary. The checker reads the enrolled ledger, recomputes ranges from it, and compares all 576 displayed rows at each of three widths (1180, 390 and 320 CSS pixels). A fresh-directory run passed, including slider Home/End, all four route-state labels, no horizontal overflow, no page errors and no remote requests. Changing the "both meet" field to report Zone 1 alone was rejected. HTML SHA-256: `e3c71bd9e3a897fc689b1f94428d4073dd394f9f8a616a8ef510ced849f8245b`.

## Review status
Implemented and browser-tested against the verified research ledger. No human accessibility study, external deployment, field validation, or change to the embargoed cohort. Keep the synthetic badge visible when integrating into the review package.
