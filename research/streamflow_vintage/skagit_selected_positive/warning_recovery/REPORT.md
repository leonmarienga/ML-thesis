# Skagit warning-side full freeze

All three earlier failed FLWSEW daily partitions (16, 18 and 19 November 2021 UTC) returned uncapped HTTP 200 ZIPs when the same URLs were tried after a pause. The 16 November ZIP contains four distinct office products, none with a matching MVEW1 segment. The other two are successful empty responses, unlike their previously retained HTTP 503 failures.

The [original bytes and failure history](../warning_result/REPORT.md) remain intact. The [recovery bundle](IEM_RECOVERY.tar.xz) changes only those three logical capture slots. Together the two bundles cover **480 of 480 planned product-hours**, with **248 distinct office member identities**. The complete query roster contains the same 27 MVEW1 segments and two dated FL.W keys (0068 and 0079) as the partial roster. This establishes completeness for the predefined archive queries, not that all original messages were archived, released, received or acted upon.

Twenty-five of the 27 admitted segments explicitly name **28.0 ft** as the flood threshold; the remaining two make no explicit threshold statement in the matched text. The [ledger](THRESHOLD.json) records each source identity and segment. This is in-window evidence for the threshold used in these archived messages, not certification of the matching 2021 station's local gauge zero. The [legacy USGS description](https://waterdata.usgs.gov/nwis/uv?legacy=1&site_no=12200500) names NGVD 1929 for gauge datum; [modern station location metadata](https://waterdata.usgs.gov/monitoring-location/12200500/) describes the station altitude datum separately. Do not use either as an event-specific local-stage conversion. Retain the 28.0-ft analytic threshold and limit historical operational interpretation if the local reference cannot be independently established.

No river-stage outcomes were retrieved in this phase. This freeze permits the next phase to retrieve and review the previously fixed USGS series without changing either the selected control or the warning roster. The two archived keys are not independent hydrological events. Do not infer warning sensitivity, original public receipt, funding or operational effectiveness from this case.

## Clean replay

Run from the study directory with the pinned request plan. Use the intact prior tar, Python stage-free audit and Node checker under warning_result; the new package is a delta.

```sh
mkdir clean-recovery
tar -xJf warning_result/IEM_EXACT.tar.xz -C clean-recovery
tar -xJf warning_recovery/IEM_RECOVERY.tar.xz -C clean-recovery
sha256sum -c warning_recovery/SHA256SUMS
python -I -S -B warning_recovery/merge_replay.py clean-recovery/captures clean-recovery/recovery_attempt clean-recovery/merged | cmp - warning_recovery/OVERLAY.json
python -I -S -B warning_result/audit_iem.py clean-recovery/captures > clean-recovery/prior.json
python -I -S -B warning_result/audit_iem.py clean-recovery/merged | cmp - warning_recovery/WARNING_LEDGER.json
node warning_result/verify.cjs clean-recovery/merged warning_recovery/WARNING_LEDGER.json | cmp - warning_recovery/CHECK.json
python -I -S -B warning_recovery/verify_threshold.py clean-recovery/merged clean-recovery/prior.json warning_recovery/WARNING_LEDGER.json | cmp - warning_recovery/THRESHOLD.json
```

Exact overlay bytes rebuilt twice. A one-byte change in a recovered ZIP was rejected before completing the merge. The independent Node reader reconciled the full set of archive identities against the Python audit. No frozen Track A or FY2025 data used.
