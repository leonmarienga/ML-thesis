# Offline evidence links for the 77-page supervisor-review edition

The sealed package contains all required files for 22 distinct relative evidence destinations, but the original offline HTML points to them as if it lived in the repository tree. Those paths do not resolve from the extracted reader. This affects 23 link occurrences, including the six-band methodology, companion reviewer guide, model gates and funding reports. It does not change the editable Word, PDF, embedded figures, scoped replay outputs or scientific evidence.

The small, standard-library [companion generator](make_offline_evidence_copy.py) reads the exact ZIP and its extraction and writes `evidence-units/reading-copy-with-local-evidence.html` alongside the original. It leaves the archive, extracted original reader, source and evidence unchanged. It checks the original ZIP digest, matches the extraction's manifest to the sealed copy, validates each target's digest, and refuses to overwrite an existing companion. Readable content and HTML structure are identical; only the 23 declared link destinations change. All 26 local heading references and all external citations remain unchanged. Files linked inside individual Markdown evidence files were not tested recursively.

## Open the offline companion

Extract the complete `Thesis Evidence Units and Validation.zip`, then run:

```sh
python -I -B make_offline_evidence_copy.py "Thesis Evidence Units and Validation.zip" /path/to/extracted-package
```

Open `evidence-units/reading-copy-with-local-evidence.html` in the extracted package for local navigation. Use the sealed `reading-copy.html` for original byte-reproduction comparisons. For a plain reading route without Python, the original PDF/Word and the existing READ_FIRST.txt remain usable. Online sources still require an internet connection. This companion is not a new ZIP, submission or scientific result.

## Validation

Two independent extractions generated identical SHA-256 `9ebd7c34185c86fb3ec8521941f61a91b44df15c705f7b14b3fc18d4fa51aaf1`. At 1180 and 390 pixels Chromium opened all 22 local destinations without contacting the network, the manuscript rendered unchanged, and no page errors occurred. Mutating local evidence was refused, including after recalculating the extraction's manifest. [Link map](LINKS.tsv) and [browser receipt](BROWSER.jsonl) document the narrow scope of this check. The existing supervisor package remains the release of record.
