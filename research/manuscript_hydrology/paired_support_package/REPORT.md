# Paired evidence and logistics review package, staged locally

Built a separate deterministic 6,219,152-byte ZIP for the repaired 104-page manuscript. Two builds were byte-identical; CRC test and all 109 listed file hashes passed. The landing page offers 14 local links, four offline demos and the executed 17-cell notebook. The package includes the editable native manuscript, PDF, exact revised Markdown and 58 refreshed locators. It is standalone: the notebook and demos do not need the older ZIP. Clean extraction and an isolated Python/Jupyter process reproduced the notebook and transcript exactly. Eight Chromium navigation clicks at two widths verified all four bundled demos; the district inspector also executed its fictional receipt interaction. No external requests, overflows or page errors were observed in those tests.

```sh
python build.py OLD_100_PAGE_ZIP NATIVE_DIR SUCCESSOR_SOURCE NOTEBOOK_DIR DISTRICT_DEMO_DIR NEW_ZIP
python browser_check.py UNZIPPED_ROOT CHROMIUM
```

The build consumes the pinned repaired PDF/Word, page map, Markdown, executed notebook and two Git-hashed district demo files. Candidate SHA-256: `36d3dc6819ee2d0b3c00774dbf3df97d55ac823041643ac5df0de07cee188a7d`. The candidate remains staged: final changed-page review and Library delivery are separate. Do not resend the 100-page package already delivered on December 18. No operational or participant validation, full retraining or FY2025 outcome access.
