# Hurricane Irma: contract obligations, mission scope and Blue Roof timing

**Authentic documentary audit, not a training label.** Source vintage: [GAO-18-335](https://files.gao.gov/reports/GAO-18-335/index.html), published February 28, 2018, describing a December 31, 2017 contracting snapshot (59 calendar days earlier). The Irma section pairs FPDS-NG contracting analysis with agencies' reported advance-contract figures. These statistics track procurement, not a complete ledger of FEMA Mission Assignment obligations. Approximate figures below remain approximate; they are not estimates of humanitarian need, economic damage, or funds paid.

| Quoted scope in the GAO Irma section | Reported contract amount, approximate | Band if incorrectly treated as a declaration target |
|---|---:|---:|
| All reviewed agencies' Irma contract obligations | $964 million | 6 |
| FEMA's Irma advance contracts | $459 million | 5 |
| Corps Irma advance contracts for temporary power | $12 million | 3 |
| Corps Irma advance contracts for temporary roofing | $18 million | 3 |
| Corps Irma advance contracts for debris removal | $468,000 | 2 |

These alternative scope errors would create four different bands from the same storm narrative, including both sides of the $50 million catastrophic screen. The rows are **not five labels or five events**. The broader contracting total and agency or program-specific amounts must not be added; their reported scopes can overlap. No mapping from these amounts to signed net mission-assignment postings was supplied.

## Agency, declaration and timing checks

- The [Jacksonville District's October 14 release](https://www.saj.usace.army.mil/Media/News-Releases/Article/1342984/a-september-to-remember/) describes its own Florida emergency debris clearance and says the Corps had not received a direct FEMA debris-removal assignment in that account. GAO separately reports approximately $468,000 in Corps advance-contract obligations for Irma debris removal at the December cutoff. The findings can coexist; the publications differ in geography/scope and cutoff, and neither links the amount or the miles cleared to the same numbered FEMA assignment. Do not infer that no Irma debris assignment existed elsewhere or at a later time.
- Florida's [September 5 emergency declaration EM-3385](https://www.govinfo.gov/content/pkg/FR-2017-09-21/pdf/FR-2017-09-21.pdf#page=151) and [September 10 major declaration DR-4337](https://www.floridadisaster.org/info/info2/irma-recovery/) are separate keys. The [DHS OIG declaration table](https://www.oig.dhs.gov/sites/default/files/assets/2017-11/OIG-18-12-Nov17.pdf#page=13) adds the US Virgin Islands and Puerto Rico Irma major declarations; the [Federal Register](https://www.govinfo.gov/content/pkg/FR-2017-09-25/pdf/2017-20467.pdf#page=2) adds Georgia. These are checked examples, not a complete roster. A name-only join does not identify the Florida major declaration, and related rows belong to the same storm episode.
- The October 14 Jacksonville item includes an October 2 image-caption count above 1,300 installed roof covers and three October 13 thresholds: more than 16,900 signed right-of-entry forms, more than 14,000 assessed, and more than 6,000 covers installed. The earliest stated count date is 12 calendar days before the article's date. These are lower-threshold reports, not linked household records. Subtracting two lower bounds does not establish the growth in installed covers. Dividing the December contracting total by October installations cannot produce an attributable cost per cover.

| Illustrative calendar cutoff | Count eligibility from stated data date | Eligibility from this article's displayed date | Verified original receipt |
|---|---:|---:|---:|
| October 3 | 1 | 0 | 0 |
| October 13 | 4 | 0 | 0 |
| October 14 | 4 | 4 | 0 |

The article's displayed date orders this source at day precision. It does not establish whether any numbers were shared in a prior bulletin or when an original decision-maker received them. No decision clock, signed action, reversal, or adequate accounting maturity was recovered. **Zero new comparable declaration-level funding labels.** Frozen Track A and all FY2025 outcomes were untouched.

## Replay

The GAO HTML was downloaded twice; its SHA-256 is pinned in `records.json`. Python's HTML parser and an independent Node text extraction agree on the five selected amounts, naive band implications and documentary eligibility arithmetic. Both reject changed source bytes. Jacksonville and declaration metadata were checked on publisher sources and transcribed; the Jacksonville page rendered through public index access but direct shell retrieval was refused, so its raw bytes are not represented as pinned. No raw source is redistributed.

```sh
curl -fLsS 'https://files.gao.gov/reports/GAO-18-335/index.html' -o gao.html
python -I -B replay.py gao.html | cmp - OUTPUT.json
node verify.cjs gao.html
```

Next admit an authentic amount only when its declaration and mission-assignment identifiers, signed movements, coverage and cutoff can all be reconciled. The separate contract values and progress counts are useful as administrative or logistical context, not substitute truth.
