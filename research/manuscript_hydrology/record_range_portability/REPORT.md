# T33 supervisor review archive: portable reader and integrity gate

This receipt covers the exact sealed 84-page **Thesis Record Identity and Measurement Range.zip** (45,378,877 bytes). It does not change or repack it. For review, extract the **whole** ZIP to a short local folder, then open `START_HERE.html` from that extracted folder. The current PDF and editable Word file are under `record-range/`, not the historical copies elsewhere. No shell or data-science installation is needed just to read the documents or open the local HTML demos.

## What passed

- Exact outer SHA-256 `6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f`; manifest coverage and all **739** declared payload digests matched both the ZIP contents and a new extraction.
- No duplicate, conservatively case/Unicode-colliding, Windows-reserved, absolute or parent-traversing name in the **740** entries. The longest internal file path was **128 UTF-16 units** (longest directory path: **104**). For a conservative Windows extraction, use a short directory such as `C:\\ThesisReview` rather than a deep synced folder. Keeping the absolute extraction root within 120 UTF-16 units leaves the longest file at 249 before its terminating null. This is a practical budget, not a guarantee about every extractor, share, or organization's policy. See [Microsoft's Win32 path limits](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation) and [name rules](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file).
- The relocated folder name included a space, accented text, `#` and `&`. In Linux Chromium while offline, all **16** index links resolved within that folder. Eight linked HTML pages (two manuscript editions and six demos) loaded without page exceptions or HTTP requests. The non-HTML link targets were checked for existence and content hashes, not visually reopened in native Office.
- Fourteen malformed filename fixtures and a changed outer ZIP byte were rejected. A clean relative path control passed.

## Reproduce and interpret

Optional, from this sidecar directory, using standard-library Python 3.10+:

```text
python verify_zip.py "/path/Thesis Record Identity and Measurement Range.zip"
python check_negative.py
```

Windows with the Python launcher: use `py -3 verify_zip.py "C:\\path\\Thesis Record Identity and Measurement Range.zip"`. Optionally append `--extract-to "C:\\ThesisReview"` if that directory **does not yet exist** and its parent is accessible. The validator is pinned to this release, so use the expected release package rather than altering the script to accept silent archive changes. This verification does not depend on Bash, Pandoc, Jupyter or native Word. The separate browser replay in `browser.cjs` takes an already-extracted absolute path and optional `CHROMIUM_BIN` override, and requires Playwright and an installed Chromium. The system wrapper on the test host had no bundled binary; the installed test Chromium binary passed. A native Windows extraction, Office launch, full build, and independent model retraining were not run by this receipt. The T33 notebook remains a scoped archived-evidence replay. It does not unlock the FY2025 embargo, add participant evidence, or approve submission.
