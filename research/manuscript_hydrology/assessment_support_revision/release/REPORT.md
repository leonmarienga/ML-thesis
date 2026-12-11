# Evidence Support and Oversight: sealed supervisor-review edition

The successor archive contains the 80-page editable Word and A4 PDF, corrected offline reader, seven-cell executed T30/T31 notebook, eight pinned notebook inputs, and the six inherited offline demos. The separate 77-page archive remains unchanged. This is a supervisor-review edition, not evidence of supervisor receipt, institutional clearance, or university submission.

| Seal | Value |
| --- | --- |
| Archive name | Thesis Evidence Support and Oversight.zip |
| Bytes | 38,776,283 |
| SHA-256 | `9e1eb0892a5a55a55cf1767d964b232e88913fa5e15d640b549f28d7f578a7af` |
| Exact predecessor SHA-256 | `a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2` |
| Source, proof and notebook snapshot | `383ab37ca4b0f50eea0afcc16082f02f1843dded` |
| Overlay manifest SHA-256 | `91250f2f64a47cb3c777eaa28bbc13a620fdd03bea68e0b6639886af0170179c` |

Two archive builds matched byte for byte; the author's Library copy was separately downloaded and matched. All 695 payload checksums passed after clean extraction; 655 predecessor files are byte-identical in their original locations, with the two replaced index files also preserved. Re-staging produced the same 37-file overlay. A one-byte mutation of an evidence table was refused before writing an archive.

The clean replay rebuilt the T30/T31 source and reader and reproduced the new notebook's transcripts and executed bytes from a separate in-process Jupyter kernel. The reader resolved 23 relative links to 22 verified prior archive targets; all internal anchors, 11 figures and T31 rows were checked at 1180 and 390 CSS px. All six demos loaded offline at both widths, with no remote requests or page errors in the checks. This release test does not rerun historical model training or imply real-world decision effectiveness.

## Use and rebuild

Extract the full ZIP and read `READ_FIRST.txt`. Verify `sha256sum -c SHA256SUMS`, then run `bash assessment-support/replay.sh "$PWD" /path/to/new-empty-directory`. To reproduce the archive itself, first extract the exact predecessor and reconstruct the recorded native proof and source/HTML using the [manuscript proof](../formatted/REPORT.md) and [source recipe](../REPORT.md). In the source build directory, call the exact source `Manuscript_Source.md` and the original rendered HTML `raw.html`. Use an authorized checkout of the recorded snapshot:

```sh
bash stage.sh extracted-predecessor /path/to/ML-thesis native-proof source-build overlay
python -I -B assemble.py predecessor.zip overlay OVERLAY.sha256 successor.zip
```

The original archived native files are pinned by digest; separate native rebuilds can differ in file metadata even when the checked document payloads and rendered pages agree. The root checklist inside the ZIP is the inherited snapshot, not the current project checklist. No FY2025 access, authentic new funding outcomes, participant evidence or promotion.
