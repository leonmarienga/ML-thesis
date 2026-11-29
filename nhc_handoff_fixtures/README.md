# NHC/WPC edition-aware extraction: independent eight-fixture check
A [separately locked four-storm protocol](https://github.com/leonmarienga/ML-thesis/commit/9f852c7e7387034bd02ff2e7c1cffdea03d2dd48) compared the last two official Atlantic forecast/advisory editions for each of Florence (2018), Cristobal (2020), Henri (2021), and Ophelia (2023). None of those storms was in the prior 39-cutoff NHC source audit. The fixed small late-edition sample is not representative; no forecast or allocation performance was scored.

Six of eight cases passed exact normalized-body, identity and original header-clock checks; all six were KNHC. Neither failure was treated as a clean match:

- Florence .068 (nominal 09:00 UTC, 16 September 2018): the NOAA Web page is marked corrected. IEM metadata for the regular ID advertises one object, but the actual unrestricted duplicate-aware response returns *both* editions: regular WMO 08:43 and corrected WMO 08:52, with different bodies. The explicit CCA ID repeats the corrected body. This independently reproduces the earlier Dorian lesson that nominal tags and product counts alone do not identify usable editions, here even with both actual headers before nominal.
- Ophelia .012 (nominal 09:00 UTC, 24 September 2023): the official archive provides a Weather Prediction Center KWNH forecast/advisory body, but the IEM date queries with KNHC and KWNH did not return a matching TCM in the ±15 minute window. The same-time KWNH TCP is not a substitute. Acquisition through this path did not establish corroborated new WPC coverage or exact first public release. The finding is scope-specific: no statement that the actual bulletin was unavailable then. NOAA [announced operational WPC TCM/TCD products from May 2023](https://www.weather.gov/media/notification/pdf_2023_24/scn23-18_wpc_tropical_text_products_t2o.pdf).

Five synthetic parser regression tests passed (KWNH, explicit KNHC delegation, month boundary, corrected variant, missing trailer). They establish logic behavior, not independent archived WPC ingestion. Replay from 36 captured source files was byte-identical with SHA-256 d06b71e126115c2f77488b76f14eb2c1d01eb2b3c68c106b6ebd5c4c53d9d1a8. A separate source check confirmed the final index entries, all eight HTML hashes and the WMO fields. Run the following from here:

    mkdir -p acquired
    python fetch_indexes.py
    python -I -S fixture.py acquired result-rebuilt.json --acquire
    python -I -S freeze_inputs.py acquired
    python -I -S verify.py result-rebuilt.json acquired
    python -I -S tests.py

Compare the SHA-256 manifest before making reproducibility claims. Raw archives are not redistributed. Do not count WMO, nominal or IEM decoded product clocks as independent receive timestamps. The 39-cutoff pilot and research release are unchanged. Close this limited fixture task; a stronger timing claim would first need independent contemporaneous receive evidence.
