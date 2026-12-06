# Chapter 6 synthesis: five answers and a defensible endpoint

The earlier 64-page technical proof carried 18 overlapping conclusion paragraphs accumulated during study updates. This source-only revision organizes the conclusion around the original five research questions and one statement of defensible use. It now states the benchmark and its held-out-target restriction together; distinguishes transfer and archive verification from reliable warning; separates study assumptions from field recommendations; and closes on specific evidence requirements rather than serial addenda.

All scientific evidence and earlier results remain in the unchanged chapters, appendices and results ledgers. [TRACE.tsv](TRACE.tsv) maps the 18 prior paragraphs to their new themes. The 91.01% retrospective classification value, four outcome-dependent routing rules, 143 unopened FY2025 outcomes, signed-ledger gate, no independent warning-sensitivity claim and no measured human effect remain explicit. The memo does not change the research policy or establish funding, warning or deployment readiness.

## Rebuild

Recreate the exact [Appendix V parent source](../REPORT.md) and save as `parent.md` (SHA-256 `c7ee2b6e1850695e6ad789ffbbdd198476f7e006a1990c2e4c5f9c71224a6280`). Then:

```sh
sha256sum -c SHA256SUMS
python -B -I -S consolidate.py parent.md revised.md
patch --batch --fuzz=0 -o via_patch.md parent.md CONCLUSION.patch
cmp revised.md via_patch.md
python -B -I -S verify.py parent.md revised.md | cmp - CHECK.json
```

The exact chapter assembly and strict patch agree. The [scope receipt](CHECK.json) records the shorter conclusion, six chapters, 33 retained tables, and exact content before and after Chapter 6. The current Word/PDF proof and executed Appendix V notebook were not overwritten. A later render and portable package must identify this synthesized revision explicitly.
