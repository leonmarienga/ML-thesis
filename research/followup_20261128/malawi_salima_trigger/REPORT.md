# Salima early action: threshold, location and implementation are separate

**Case:** MDRMW023 / sEAP2024MW01. Documentary evidence for RQ5/RQ4 design, not a new model evaluation, proof of causal benefit, or a verified decision-time replay. No private beneficiary data, FY2025 outcome, or thesis package change.

## What the evidence establishes

1. **Published rule and reported trigger.** The [approved pluvial-flood protocol](https://www.anticipation-hub.org/Documents/EAPs/sEAP_Malawi_Pluvial_Floods.pdf#page=6) and [January activation notice, p. 2](https://www.anticipation-hub.org/Documents/EAPs/sEAP_Activation_Malawi_Floods.pdf#page=2) specify alert and warning for readiness; rainfall or cyclone forecast and exposure criteria use a 3–5-day window. The activation tier describes gauge readings above alert at two or more stations and modeled inundation affecting at least 30% of households in risk zones with 2–5 days' lead. The notice says both tiers were satisfied. It supplies no sufficient dated raw gauge series, native inundation output, forecast receipt ledger or measured actionable lead time. The same notice says earlier episodes with reported impacts did not trigger because forecast lead time was insufficient. That is not a measured false-negative frequency.
2. **Choose location after a reported trigger.** The January notice names several locations with severe risk and gives saturated soils as the reason to prioritize Salima. The [later operations update, p. 2](https://go-api.ifrc.org/api/DownloadFile/96498/MDRMW023sEAP_OU) describes water-level trends and threshold guidance; preserve its phrasing separately rather than claiming an authenticated series for soil or water. Salima's selection is best coded as **prioritization**, not a documented exception to the national trigger. By contrast, the [Kenya Lower Tana case](https://github.com/leonmarienga/ML-thesis/blob/3843cce1da71b63b785ee0653cbf5be87565a7f3/research/followup_20261128/tana_activation/REPORT.md) documents acting despite a low GloFAS signal, with other evidence explicitly cited. Neither case establishes a human-versus-AI effect.
3. **Authorization is not execution.** The January notice presents planned cash for 1,000 people in one table and for 1,000 households in its detailed text. The [later update, pp. 2 and 5–6](https://go-api.ifrc.org/api/DownloadFile/96498/MDRMW023sEAP_OU) identifies a 1,000-household operational target and reports **zero achieved** for cash. It gives the short window, incomplete readiness, beneficiary registration in a district not previously prioritized, provider advance-deposit requirements and local resource limitations as reasons. It separately reports some warning, preparation and shelter activity. Do not infer overall failure from cash, or treat a planned intervention as an actual recipient outcome. The update's extension to October 2027 was a request, not verified approval.

## Conflicts and accounting

| Field | January record | Later record | Treatment |
| --- | --- | --- | --- |
| Trigger date | Cover lists 5 Jan 2026 | April update cover lists 7 Jan; narrative places DCCMS issuance on 6 Jan | Keep all labels; exact trigger time and conflict resolution unverified |
| Document clocks | Notice cover 7 Jan; [IFRC index](https://www.ifrc.org/appeals?disaster_type%5B0%5D=55) lists activation on 8 Jan | Update cover 30 Apr; IFRC index date 25 Aug | Report labels separately; no first-public receipt or publication delay inferred |
| Budget | CHF 219,287 programme cover; CHF 76,768 early-action component | CHF 53,039 early-action tranche; CHF 81,688 readiness/preposition tranche | Not synonymous with each other, cash to households, or FEMA obligations |
| Expenditure | Planned amounts only | CHF 50,380 narrative spend and CHF 84,347 balance of CHF 134,727 disbursed | Three displayed spend rows total CHF 47,637.80; difference CHF 2,742.20 remains unreconciled |

The original programme components sum to CHF 219,288, CHF 1 above its cover figure. The source does not explain it. Do not recalculate a new official budget or infer final payment from the difference. The [separate broader emergency MDRMW025](https://go.ifrc.org/emergencies/7742) is not used to fill any missing term.

## What a viewer can show

Log four distinct fields: **reported trigger status**, **local rationale and source time**, **selected district**, and **reported implementation by activity**. Retain the two trigger date labels as competing records and leave first availability null. The eventual study must still distinguish an algorithm's recommendation from the rationale and plan selected by a participant, and obtain applicable ethics approval. A documentary case is not performance evidence for the viewer.

`python -I -S audit.py | cmp - receipt.json` checks the distinctions and exact arithmetic. The three public PDFs matched [pinned hashes](sources.sha256) on acquisition; original documents are not redistributed here. Download `notice.pdf` and `protocol.pdf` from the above Anticipation Hub links without page fragments, and `update.pdf` from the IFRC download, then run `sha256sum -c sources.sha256`.
