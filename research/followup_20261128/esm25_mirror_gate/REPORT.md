# ESM25 mirror: metadata support count and historical station orientation

**Decision: do not fit the proposed retrospective transfer on this snapshot under the screened constraints.** A new acquisition path worked, but this release supplies only 3/0/3 candidate episode groups across the three date windows. These are proxy groups before complete independence and channel verification, not proof of eligibility. Do not tune the windows or site/source rules to get a test result.

## Static source and isolation

On 29 November 2026 the [GFZ SeisBench mirror](https://seisbench.gfz-potsdam.de/mirror/datasets/esm25goodmp/) returned the [ESM25GoodMP CSV](https://seisbench.gfz-potsdam.de/mirror/datasets/esm25goodmp/metadata.csv). HTTP 206 verified the 16,384-byte prefix and total size; HTTP 200 with the same ETag `"16f526b3-654ed252dba00"` returned the full 385,164,979 bytes. The response was hashed and streamed through a strict column allowlist. It does contain amplitudes, but the raw response and amplitude cells were not retained, printed, used as features or consulted for decisions. The local analysis read only the 31-column metadata projection and produced aggregate output. This is not a certified independently held confirmation set. No waveform file was requested. [ESM25 release DOI and quality provenance](https://doi.org/10.13127/ai/esm25); [separate ESM v3 archive](https://doi.org/10.13127/esm.3). The mirror and the live API represent related exports, not independent observations.

The header and byte integrity receipts are in `projection.json`. The CSV contained 64,213 record rows and the metadata projection contained 6,090 distinct ESM origins. This is the good manually processed subset used for this count, not all 6,784 origins documented across good and bad classes. Dates are event origins, not proof of first availability for any relief decision.

## Provisional support

Using the same date windows as the prior ESM source probe, start with all projected events before filtering individual records. Connect origins within 30 days and 75 km and exclude groups crossing windows or touching the broad 2016–2017 central Italy discovery mask. Require Mw 5.0–7.8, depth 0–35 km, named magnitude and mechanism sources, Rjb 1–80 km, a source segment ID and geometry reference, preferred Vs30 180–1300 m/s, and processed records. Keep at least five sites in an event after removing ambiguous network–station choices. The stricter proxy additionally requires distinct U/V codes and azimuth separation within 5° of perpendicular. That criterion does not establish dip for all records.

| Window | Export rows | Mw/depth/mechanism | Then Rjb | Then segment reference | Then site and processing | Azimuth-proxy sites/events/groups after grouping | Groups with measured Vs30 as well |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2000–2017 | 35,102 | 5,167 | 1,479 | 722 | 287 | 87 / 6 / 3 | 3 |
| 2018–2020 | 9,940 | 1,056 | 4 | 4 | 4 | 0 / 0 / 0 | 0 |
| 2021–2024 | 14,387 | 1,557 | 130 | 130 | 109 | 103 / 4 / 3 | 2 |

The mid-window fails even before orientation or independence is challenged: four records cannot supply five sites for an event. None of the three splits is close to the earlier separate NZ design's 20/10/20 group-size reference. The result is specific to this snapshot and screen, not to the whole of European seismology. The mirror lacks the live flatfile's dedicated Rjb source-segment link; the presence of an event segment reference is a proxy. Mechanism and depth are not a validated tectonic regime. The groups are derived only from archive events; published sequence membership and cross-study overlap were not certified. A future distinctly scoped archive effort would need working independent source support, not a relaxation prompted by these counts.

## Exact StationXML join for the earlier discovery rows

Italy's [RAN station index](https://ran.protezionecivile.it/IT/stazioni.php) links its [operator-authored StationXML bundle](https://ran.protezionecivile.it/data/zip/StationXML_IT.zip). The archive returned 10,170,259 bytes; its SHA-256 and the hashes of the two XML entries are in `stations.json`. At 2016-10-30 06:40:18 UTC, match network IT, exact station AMT or NRC, empty location code and exact HGE/HGN and HGZ epochs. HGE/HGN azimuths agree exactly with the ESM discovery rows: AMT 90°/0°, NRC 270°/180°. All four horizontal dips are 0°. HGZ controls have −90° at AMT and +90° at NRC. The [FDSN definition](https://docs.fdsn.org/projects/stationxml/en/latest/reference.html#dip) defines dip from horizontal. This resolves the apparent inclination-documentation conflict on those two instrument epochs; it does not certify the field over other sites, exports or time periods. AMT changes from HG to HN after 24 March 2021, illustrating why current station labels alone are insufficient. Blank locations were not coalesced with location 00.

## Replay boundaries

Use the exact CSV URL above with identity encoding, bounded bytes and the recorded ETag (HTTP If-Match), piping to `python project.py projected.csv`. Confirm the receipt before running `python support.py projected.csv`. For orientation use `python station_check.py StationXML_IT.zip discovery.csv`, where the exact prior discovery URL is in [the two-station audit](../esm_v3_discovery/REPORT.md). The code checks only the specified inputs and does not fit a model. Two aggregate and station runs matched byte-for-byte. The repository contains only scripts and receipts, not the full archive, projection or waveforms. This work does not involve FEMA obligations, embargoed outcomes, damage, unmet need, or actual resource allocations.
