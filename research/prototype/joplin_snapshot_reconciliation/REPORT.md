# Portable check for the Joplin warning-review snapshots

The [sealed 84-page review package](https://github.com/leonmarienga/ML-thesis/blob/079c0a0b0335137484f1f48ad33b6e5b4c1e4e66/research/manuscript_hydrology/record_range_revision/release/REPORT.md) exposes copyable JSON in the Joplin warning viewer. A screenshot or a copied count cannot establish which version was selected. This companion independently reconciles the actual copy field to the pinned [warned-product ledger and assessment clocks](https://github.com/leonmarienga/ML-thesis/tree/517244c4a611d67f27e089dcf1c2b985024d1ec2/research/followup_20261128/joplin_warning_gate), including IDs, row order, geometry strings and digests. It works without the original browser view or a network connection. It complements the [original browser interaction tests](https://github.com/leonmarienga/ML-thesis/blob/3da974fd3327507f732003571fa1f3f7e2ea3199/research/followup_20261128/joplin_evidence_viewer/REPORT.md), which already checked all displayed cutoff minutes and selected snapshot counts; this is not another display sweep.

The source JSON supplies the issue-only caveat in prose, and its retrospective interval array supplies numbers without attaching each value to an endpoint. The converted record explicitly sets recipient receipt to unverified and decision-time lead to null. When requested, the later-assessment section pairs 17/19/21 minutes with the NWS survey/radar touchdown estimate, western-suburb entry and Schifferdecker Avenue crossing, respectively. It retains the NIST and NCEI timings separately. Before 22:17 the retrospective section can describe 0031 but marks that original target warning as outside the issued list. The warning 0030 naming Joplin does not resolve the target storm. No issued-mode conversion includes later attribution or event times. These properties preserve the source's meaning rather than certifying who had seen a warning.

## Repeat

The supplied CSV/TSV match the audited source blobs. The exact input HTML is `viewer-joplin-evidence.html` from the sealed review ZIP, SHA-256 `0a2ba3abf67ee245b50659d73b7b4973911bf72c8d8dd014bff585d2ba153522`.

```sh
sha256sum -c SHA256SUMS
python -I -B -S check_snapshot.py ISSUED_NATIVE.json | cmp ISSUED_CHECK.json -
python -I -B -S check_snapshot.py REVIEW_NATIVE.json | cmp REVIEW_CHECK.json -
CHROMIUM=/path/to/chromium python -B capture.py /path/to/viewer-joplin-evidence.html clean-capture | cmp CHECK.txt -
cmp clean-capture/issued.json ISSUED_NATIVE.json
cmp clean-capture/review.json REVIEW_NATIVE.json
```

The optional capture needs Playwright for Python and local Chromium. Two clean Chromium runs produced identical 22:30 snapshots in both views. Each run reconciled 40 native snapshots across two widths, both modes and ten cutoffs, without browser errors or HTTP requests. Ten altered snapshots and a one-byte ledger edit were refused. The checker also passed from a directory with no viewer or underlying warnings, using just the example JSON and two ledgers. Exact content reconciliation is not a signature, proof of original receipt, general-format parser, or validation of a live system. This research QA companion neither changes the sealed HTML nor enters a study treatment arm. No participant runs, funding values, operational decisions or embargoed outcomes were involved.
