# DOE bulletin public-release evidence: fixed edition-1 pilot

**Finding.** No new decision-time outage feature is admissible. On 28 November 2026, the [Internet Archive availability endpoint](https://archive.org/wayback/available) returned an exact original-URL snapshot identifier for all 14 fixed candidate URLs across 11 of the 13 listed events. Every returned capture was **after** its event's +72 h deadline; zero nearest capture identifiers met the +24, +48, or +72 h cutoffs. The closest late match was supplemental Helene (+31 h 17 min 20 s after its +72 h deadline); the next was Fiona (+9 d 16 h 43 min 57 s). The Nicholas and Sally index series lacked a separately identifiable edition 1 under the frozen index extractor and remain in the denominator as unqueried. The 14 URLs are not necessarily 14 publications: Barry, Delta and Zeta each supplied both a landing/article URL and a separate asset URL; no version equivalence was assumed.

This is a negative **availability screen**, not evidence that the reports were published late or that earlier snapshots never existed. The service returned one nearest match per URL at the +72 h query time. Earlier captures could be missing from the index, under a different URL, or not returned by a nearest-match lookup. No archive replay pages or report payloads were fetched by the audit; no outage values were extracted into research inputs. The report issue/distribution label on the current [Fiona edition](https://www.energy.gov/sites/default/files/2022-09/TLP-CLEAR_Fiona_DOE%20Situation%20Update_1.pdf) and [Helene index](https://www.energy.gov/ceser/hurricane-helene-situation-reports) are not independently dated public-access evidence. DOE's [October 7 Helene readout](https://stage.energy.gov/articles/readout-energy-secretary-granholm-and-deputy-secretary-turks-conversation-electricity) describes daily posting but postdates the +72 h cutoff and does not timestamp the exact first edition. A bounded public web discovery screen surfaced these records and retrospective index pages, but no qualifying independently dated exact first-edition publication in the inspected results. This search does not establish absence. No exact geographic observation clock was evaluated because no screened edition passed the release gate.

## Reproduce

From this directory, Python 3.11+ standard library only:

```bash
python -I -S -B test.py
python -I -S audit.py ../doe_situation_index/results/index-links.csv \
  ../doe_geography_lock/geography-lock.csv wayback-ledger.jsonl /tmp/release-screen-replay.csv
cmp release-screen.csv /tmp/release-screen-replay.csv
```

The JSONL ledger preserves the parsed endpoint responses as obtained on the acquisition date, serialized deterministically. The Python source pins both upstream SHA-256 values. The eight unit tests cover inclusive cutoffs, a later-only match, unresolved capture clock, wrong original URL, echoed timestamp mismatch, a late capture, lookup errors, and distinctions between no snapshot and no indexed edition. An independent SQLite comparison of the 14 timestamps against each of the three frozen cutoffs returned zero in all three columns; replay was byte-identical. A fresh live query can change as the index evolves and must be saved to a distinct ledger using `--acquire`.

**Decision.** Do not estimate an outage feature, infer release time from a filename or header label, or treat a late archive hash as a matching contemporary edition. Phase 1 is complete at the declared bound. Revisit only if new exact publication or archived-vintage evidence emerges, including other enumerated editions under a new preregistered protocol. Move follow-up capacity to another authentic-data or physics-informed task; nothing here changes frozen Track A, the embargo, the review package or the claims in it.
