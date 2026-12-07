# Addendum provenance and checks

The sealed baseline is the 64-page [Warning Clock and Gauge Evidence edition](https://github.com/leonmarienga/ML-thesis/blob/7374fb95b311f2533a6c619c8268fc053490dd00/research/manuscript_hydrology/clock_control_revision/release/REPORT.md). Chapter placements follow the existing fixed-calendar warning audit, RQ4 evaluation and conclusions. The addendum is a separate source document, not a new rendered edition. Its table is an audit companion, not a numbered manuscript table. Nothing was submitted to the university or communicated to study participants.

For a clean evidence replay, retrieve each GitHub path at its full commit in [SOURCES.tsv](SOURCES.tsv) into `evidence/`, using the filename in the first column. Keep exact bytes. The script checks Git blob hashes first, then independently extracts counts and values and recalculates the two conditional-versus-aggregate contrasts with rational arithmetic. It does not recover source measurements, re-estimate policies, authenticate dissemination, or retrain models.

```sh
sha256sum -c SHA256SUMS
python -I -S -B verify.py | cmp - EVIDENCE.tsv
```

Cedar Rapids is an authentic archive check; the allocation stress test is fictional. The binary review archive and all computations it includes remain unchanged.
