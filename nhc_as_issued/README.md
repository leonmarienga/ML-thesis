# As-issued tropical-cyclone guidance: initial 39-cutoff archive audit
An archived forecast can carry different clocks: guidance initialization, bulletin declared issuance and WMO header. Neither an archive index timestamp nor a header alone establishes when a particular edition was available. The [2017 NHC verification report](https://www.nhc.noaa.gov/verification/pdfs/Verification_2017.pdf) documents the ordinary three-hour lag between operational forecast initialization and package issuance. Special and corrected products must be distinguished individually.

## Locked screen
The [locked timing protocol](https://github.com/leonmarienga/ML-thesis/commit/2d955449796c5584b60ed0aeae84e5e442397ceb) applies the [existing retrospective landfall and cutoff roster](https://github.com/leonmarienga/ML-thesis/commit/6ffc132d79cd616ef7b14952499372ad75c73a92), without using funding outcomes. The nominated product is the latest index forecast/advisory within the 12-hour window. There is no forward fill and no older substitution upon failure. The [Iowa Environmental Mesonet archive curator](https://mesonet.agron.iastate.edu/onsite/news.phtml?id=1408) describes systematic text archiving since 2008 and possible duplicates. IEM clock strings are product metadata, not receipts; this compares independent archive copies of an original bulletin, not independent observations of dissemination or of the storm.

The [ledger](ledger.csv) gives **11/39** timing-supported cases under this screen: 6 at +24 h, 3 at +48 h and 2 at +72 h. Of the remaining cases, 16 had no recent index nomination (eight each at +48 and +72 h), nine matched but had a WMO header **16–27 minutes earlier** than nominal, two failed the full-candidate parser completeness rule, and one lacked a matching KNHC identity. The nine early header cases fail the preselected ±15 minute consistency tolerance, but they are not evidence of late publication. The last three failures are source/pipeline limitations, not physical absence. Case counts must not be used as rates for hurricanes generally.

### Version and agency handoff diagnostics
- **Dorian .017**, outside the 39 cutoffs: same storm / number / nominal 15:00 UTC identifies two different normalized bodies; the as-archived WMO clocks are 14:53 for the regular and 15:03 for the corrected variants. The NHC Web archive body matched the corrected one, and IEM's query for the nominal regular ID returned both versions. Neither corrected wording nor post-correction values may be backdated to 14:53 or 15:00. The test excluded the case instead of selecting a version favorable to the study.
- **Fiona +48 and +72 h:** concurrent Atlantic cyclone Gaston had a WPC delegation line between the center/ID and date. The strict parser rejected the complete candidate inventory, even though it found the Fiona matches. Preserve this known false-blocking mechanism; a generalized parser should explicitly support the delegation line and still fail closed on unidentified variants.
- **Helene +24 h:** the initial KNHC-only screen gave no match. A targeted source check after the locked run identified WPC (KWNH), not KNHC, as bulletin .019's issuer. In the [all-issuers listing](https://mesonet.agron.iastate.edu/api/1/nws/afos/list.json?pil=TCMAT4&date=2024-09-28), the [IEM KWNH bulletin](https://mesonet.agron.iastate.edu/api/1/nwstext/202409280300-KWNH-WTNT24-TCMAT4?nolimit=true) has WMO 02:49 UTC and nominal 03:00 UTC before the 03:10 cutoff, with normalized body matching the archived NOAA edition exactly. This is a schema/provenance diagnosis on an already inspected case, not a revised cohort result or proof of public release minute.

### Reproduction
Create an acquired/ directory and run:

    python fetch_indexes.py
    python gate.py acquired run.json --acquire
    python freeze_inputs.py acquired
    python -I -S gate.py acquired run.json
    python public_ledger.py run.json
    python verify.py run.json acquired

Compare the [109-input manifest](inputs.sha256.tsv): 13 NOAA indexes, 24 NOAA pages including the stress test, 24 KNHC daily lists, and 48 IEM responses. For the reported capture, two isolated offline runs were byte-identical, SHA-256 e5d92ffa704f7a912010d8656f102ee9f3a511c19c2a569d305bfe02fc21d378. The optional Helene handoff test uses verify_helene_handoff.py with the NOAA HTML, linked IEM bulletin and listing. Raw source files are not redistributed; record changed source hashes as a new snapshot.

The next evidence gate is a separately locked WPC-aware/correction-aware parser tested on untouched storms, not model fitting on these 13 cases. No FY2025 access, frozen Track A change or change to the delivered supervisor-review package.
