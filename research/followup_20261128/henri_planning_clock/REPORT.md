# Henri: a numbered advisory does not timestamp downstream mission estimates

**Status: authentic archive provenance, no decision-time release admitted.** A new USACE planning source is distinct from the research ADCIRC hindcast and from verified CO-OPS water levels. These two editions refer to one storm. No held gauge, funding, aid delivery or FY2025 outcomes were loaded. The two PDFs were inspected through their indexed text, not downloaded and hash-pinned; the JSON contains a transcription of the exact selected fields.

## Clock separation

The [NHC forecast/advisory 18](https://www.nhc.noaa.gov/archive/2021/al08/al082021.fstadv.018.shtml) and [20](https://www.nhc.noaa.gov/archive/2021/al08/al082021.fstadv.020.shtml) name Henri AL082021 and give explicit UTC issue labels. The numbers and issue dates identify the reference advisories corresponding to the [USACE planning edition 18](https://www.usace.army.mil/Portals/2/docs/Emergency%20Ops/Disaster%20Impact%20Models/Current%20Season/2021/Henri_Adv_18.pdf#page=1) and [edition 20](https://www.usace.army.mil/Portals/2/docs/Emergency%20Ops/Disaster%20Impact%20Models/Current%20Season/2021/Henri_Adv_20.pdf#page=1). This pairing does not authenticate the exact underlying GIS inputs. USACE cover clocks for Washington, Chicago and Los Angeles agree after daylight-offset conversion.

| Advisory | NHC issue UTC | USACE content-update label UTC | Same cover's display clock UTC | Difference from issue to update label |
| --- | --- | --- | --- | --- |
| 18 | Aug 20 09:00 | Aug 20 13:02 | 13:02:47 | 242 minutes |
| 20 | Aug 20 21:00 | Aug 20 22:19 | 22:19:17 | 79 minutes |

These differences are **label differences, not measured latency**. The covers do not establish first public publication, first agency receipt, or first availability of any model field. Their date labels and the archive crawl date are not event-time transmission records. For the exact dated edition, a cutoff before its own update label cannot use it as the verified artifact; after that label it is still only a candidate unless receipt is established.

At six deliberately chosen teaching cutoffs, selecting the latest report by reference NHC issue alone selected a too-early edition twice relative to its own content label. At 09:30 it selected 18 when neither planning edition had a compatible content timestamp; at 21:30 it selected 20 where only 18 cleared the body-label check. Under the stricter first-release rule neither edition is admitted at any of the six. This counterexample is not an empirical misclassification rate and the cutoffs are not historical decision records.

## Why the edition matters

The entire named summary changed from 29 to 37 counties. The planning population changed from 12,788,019 to 19,567,518; modeled debris rose from 1,560,473 to 1,759,901 cubic yards; estimated temporary roofing fell from 6,242 to 4,388 units. These are values from the [USACE advisory 18 mission summary, page 13](https://www.usace.army.mil/Portals/2/docs/Emergency%20Ops/Disaster%20Impact%20Models/Current%20Season/2021/Henri_Adv_18.pdf#page=13) and [advisory 20 mission summary, page 11](https://www.usace.army.mil/Portals/2/docs/Emergency%20Ops/Disaster%20Impact%20Models/Current%20Season/2021/Henri_Adv_20.pdf#page=11). The reports describe mission estimates limited to surge and wind impacts. These are different forecast vintages and different county rosters, not matched geographic outcomes. The population is a summary field, not a count of people who experienced damage, needed aid, or received service. The roofing estimate is not actual installation, the debris estimate is not a measurement, and none is a FEMA Mission Assignment dollar obligation. Do not backfill the later estimate into the early stage or infer how much of a change is attributable to track versus scope.

## Handoff and replay

`python -I -S audit.py | cmp - receipt.json` checks the time conversion, illustrative cutoff contrasts and summary arithmetic. Cite the PDF page and preserve source, reference advisory, intended report generation/update, actual availability (if found), valid time, coverage and endpoint type separately. To admit these editions as decision-time features, first authenticate versioned output bytes, exact original artifact access/release and a roster/field crosswalk. To validate use independently observed impacts or service outcomes with matched definitions and dates, not the companion published forecast or hindcast. This gate supplies no new held-water-level match, model skill, or independent catastrophe funding result.
