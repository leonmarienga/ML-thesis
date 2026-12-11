# Record Identity and Measurement Range: sealed supervisor-review edition

Use `START_HERE.html` after extracting the fixed archive. The current edition contains the editable Word manuscript, 84-page A4 PDF, offline HTML, six inherited offline examples, ten pinned T32/T33 study reports and the executed T32/T33 notebook with its nine exact inputs. Previous review editions and their evidence remain intact. This is a research and supervisor-review package, not evidence of approval, receipt or university submission.

| Seal | Value |
|---|---|
| Archive | Thesis Record Identity and Measurement Range.zip |
| Bytes | 45,378,877 |
| SHA-256 | `6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f` |
| Predecessor SHA-256 | `9e1eb0892a5a55a55cf1767d964b232e88913fa5e15d640b549f28d7f578a7af` |
| Overlay manifest SHA-256 | `9c72efd1e068b40bd1ee2eae5b4f769b1c0341f8f5ce4e37a0145c309dcd09c6` |
| Source/proof/notebook snapshot | `7657f9a9a37d015fb98c772c55ce5f590cef8d8b` |

Three independent assembly passes yielded matching ZIP bytes. Clean extraction verified 739 payloads; 694 predecessor files remain byte-identical at their original paths, and the two superseded indexes are copied verbatim under `record-range/archived-index/`. A one-byte overlay change was refused before a new archive was written. The exact PDF, Word, source and executed notebook matched their prior proof hashes. The root checklist is historical; the linked `record-range/THESIS_COMPLETION_CHECKLIST.md` records the snapshot at the notebook checkpoint.

The clean copy rebuilt the T32 and T33 source and reader and replayed the new notebook in a fresh, in-process Jupyter kernel, reproducing its saved bytes and transcript. At 1180 and 390 CSS px, the front door and offline reader resolved their local links and reader anchors; six chapters, both new tables and all eleven figures were present. All six examples loaded at both widths without browser errors or remote requests. These are packaging, rendering and scoped replay checks, not full retraining, tests of real-world effectiveness, confirmation of participant results or new independent funding validation. Frozen Track A and all 143 FY2025 outcomes were not accessed.

## Reproduce the package

The [source revision](../REPORT.md), [formatted proof](../formatted/REPORT.md), and [notebook](../notebook/REPORT.md) document exact inputs and build and replay commands. Validate the whole extracted package with `sha256sum -c SHA256SUMS`. Run `bash record-range/replay.sh "$PWD" /path/to/new-empty-directory` to regenerate and compare source and HTML. The notebook's report gives its separate Python/Jupyter replay command.

To rebuild the ZIP from the exact earlier ZIP and overlay, take only the paths in `OVERLAY.sha256` from the sealed release, retaining relative paths. They can also be staged from the snapshot above: copy the fixed proof, T33 source, two source recipes and ten pinned reports, the notebook folder and checkpoint checklist, add the scripts and front-door files here, then generate the reading copy using the source replay recipe. Keep original renamed indexes verbatim. Run:

```sh
python -I -B assemble.py predecessor.zip overlay OVERLAY.sha256 successor.zip
```

The validated assembly used exact archived proof bytes, not native re-exports that may differ in office metadata.
