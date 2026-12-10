# RQ2: archived earthquake exposure depends on the PAGER edition

This [documentary protocol](PROTOCOL.md) uses the [USGS event API](https://earthquake.usgs.gov/fdsnws/event/1/) and native `json/exposures.json` files for three pre-2025 events. It extends the prior ShakeMap clock and grid work to population exposure. [USGS explains](https://earthquake.usgs.gov/data/pager/onepager.php) that PAGER estimates how many people are exposed at different shaking intensities and evolves as additional information is received. These estimates do not count people who actually felt each intensity, were injured, need supplies or received assistance. We did not use economic exposure, loss estimates, FEMA outcomes or measured field impacts.

| Episode | Same-track archive editions | First / release-marked after catalog origin (min) | VII+ at 60 min | VII+ at 24 h | VII+ latest archive | VIII+ at 60 min / 24 h / latest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Puebla, Mexico (2017)](https://earthquake.usgs.gov/earthquakes/eventpage/us2000ar20/pager) | 7 | 44.97 / 52.68 | 1,412,540 | 2,116,722 | 5,763,889 | 64 / 64 / 0 |
| [Nippes, Haiti (2021)](https://earthquake.usgs.gov/earthquakes/eventpage/us6000f65h/pager) | 16 | 25.06 / 32.82 | 614,445 | 1,050,624 | 1,276,858 | 0 / 645,833 / 339,757 |
| [Al Haouz, Morocco (2023)](https://earthquake.usgs.gov/earthquakes/eventpage/us7000kufc/pager) | 19 | 23.33 / 32.68 | 161,501 | 773,633 | 946,840 | 1 / 119,098 / 131,023 |

Values are sums of modeled population counts in labeled intensity bins, not head counts or precision guarantees. Each uses its own edition's map support; we did not match geographic footprints or isolate changes in motion, source solution or population layers.

**Clock and payload are separate.** No archive edition was eligible by 15 minutes in these three cases. The first archived records are marked pending. In each case the first pending exposure object and the record explicitly marked `release=true` have identical population vectors, but the latter has a later product timestamp. Latest archive editions all postdate the 24-hour cutoffs; substituting them overstates VII+ relative to the 60-minute archived estimate in all three episodes. VIII+ does not move in a uniform direction, even across successive revisions of a single event. In Morocco the release-marked record has 2,956 modeled in VIII+, versus 1 in the next eligible archived revision at 60 minutes. This is evidence of edition sensitivity, not evidence that one version was more accurate. Latest here means newest clock in the returned same product track, not independently reconstructed preference or a historical public response.

Every selected edition reconciles aggregate counts to its own country table in every intensity bin. It does not establish common geographic support: Haiti has 12 country rows at the 24-hour selection and six in the latest archive. The cutoff is anchored to the current catalog origin for retrospective consistency, not an asserted timestamp known to past users. Product updateTime, a release flag, actual first public dissemination and recipient receipt are distinct. Some post-release revisions have no explicit release flag in these records; absence is not proof of withholding or release. No prospective forecasts or decision models were scored, and no revised thesis package or historical benchmark was substituted.

## Reproduce

The [manifest](MANIFEST.tsv) pins three exact event responses and 13 exact unique exposure files. Three first-pending exposures were fetched twice and matched byte for byte; the other ten native exposure objects and the three event responses were fetched once and pinned. The reduced [ledger](LEDGER.tsv) has 15 role selections and 150 population bins; repeated roles may point to the same edition. A second implementation independently verifies all joins, exposure aggregates and country reconciliations and rejects altered inputs. Live publisher bytes can change, so a digest mismatch must be reported, not silently substituted.

With the pinned inputs materialized in a directory:

```sh
python -I audit.py /path/to/pinned-raw manifest | cmp - MANIFEST.tsv
python -I audit.py /path/to/pinned-raw ledger | cmp - LEDGER.tsv
node check.mjs /path/to/pinned-raw
```

Next scientific gate: match the actual map and population-layer vintages on common support, then compare with independent measured shaking or outcomes only when the target has a trustworthy archive and appropriate clocks. Frozen Track A and all reserved FY2025 outcomes remain unchanged.
