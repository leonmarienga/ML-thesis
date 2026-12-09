# Decision Assurance Revision: sealed supervisor-review archive

`Thesis Decision Assurance Revision.zip` is 12,871,079 bytes, SHA-256
`e21f6b1573a20a8ee2602c6d03935ee81f858c593891bfce927c0d084afa66a3`. Two independent ZIP writes are byte-identical. A private stored copy was materialized into a different directory and compared byte-for-byte. This is a later, separately versioned technical review candidate. No distribution to a supervisor or institutional submission occurred at this checkpoint.

- The six-chapter source, editable Word, 70-page A4 PDF and self-contained offline reader are the exact checked editions. All nine new source reports are included as fixed Git blobs. Existing research files and software were not rewritten to fit the new findings.
- The archive has 508 checksummed payload files: 456 unchanged from its predecessor, including all 182 protected files. A closed roster and all hashes were independently checked. An altered source receipt and an unplanned path were refused before ZIP write.
- Clean extraction verified all payload hashes and reproduced ten source editions and four archived notebook streams (seven standard-library cells per stream). Two inherited Pandoc AST warnings concern TeX fallback in the archived check, not the proof's 132 native Word equations or the reader's 132 MathML nodes. This replay does not retrain the models.
- The reader was rebuilt byte-for-byte from the extracted figures and source. Chromium opened all six demos offline at desktop and phone widths with no remote requests or page errors. Additional reserve and service checks matched 2,835 placements and 1,728 plan rows. This is fictional workflow verification, not production operation.

## Rebuild
Start from the exact [69-page Evidence Thresholds archive](https://github.com/leonmarienga/ML-thesis/blob/3315530407c3337ee2e1283fd050504f51c89cd3/research/manuscript_hydrology/decision_thresholds_revision/release/REPORT.md) (SHA-256 `0a50642ca3d46a2d259729a3ce7f1edbec18750c084019fd00fa0ea2c5426ef0`) and the [checked manuscript](../REPORT.md), [Word/PDF proof](../formatted/REPORT.md) and [offline reader](../reader/REPORT.md). Stage the exact archived formatted files (fresh-export metadata can change bytes), the current pinned checklist, and the nine pinned report texts under evidence/. Copy the supplied stage scripts and verified support files to the matching custody layout used in stage.sh. Keep any pre-existing release untouched.

```sh
bash stage.sh "$OLD" stage
python3 -B -I -S package.py "$OLD" stage STAGE_SHA256SUMS "$NEW"
python3 -B -I -S audit.py "$OLD" "$NEW"
bash mutate.sh "$OLD" stage STAGE_SHA256SUMS
```

In an empty extracted directory run `sha256sum -c SHA256SUMS` and `python3 -B -I -S replay-portable.py`. Run `bash decision-assurance/clean-reader.sh "$PWD" "$(mktemp -d)"` with Chromium, Playwright Core, lxml and Pandoc for the separate offline check. If a regeneration produces different office metadata, inspect the differences and use the proof's exact canonical archive rather than relaxing the package digest checks.

This version maintains the frozen 91.01% retrospective reconstruction and all 143 reserved FY2025 outcomes. It does not add independent signed funding labels, calibrated field forecasts, evidence from human participants or formal registration and approval.
