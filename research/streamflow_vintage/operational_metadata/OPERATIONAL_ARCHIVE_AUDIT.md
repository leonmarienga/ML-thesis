# Whitesburg short-range National Water Model archive metadata gate

30 November 2026. Coordinate/schema verification only, not forecast performance, not the retrospective v3 simulation and not the longer-lead stage protocol. One preselected nominal cycle and reach; no discharge values read.

| Item | Verified result |
| --- | --- |
| Pinned public object | [2022-07-28 00Z short-range channel output at +12h, generation 1658972714345148](https://storage.googleapis.com/national-water-model/nwm.20220728/short_range/nwm.t00z.short_range.channel_rt.f012.conus.nc?generation=1658972714345148) |
| Byte identity | 12,610,292; SHA-256 `f9909fb45a27fbe53e72f952cce893a890cd9f2498c150527012fa5390b1f443`; MD5 `664dee154c93fc4e562b835049be924c` matches archive receipt and initial HEAD |
| Native file schema | CF-1.6 NetCDF4/HDF5; `NWM_version_number=v2.2`, `code_version=v5.2.0-beta2`, `short_range`, `channel_rt`. This is the observed file tag, not an assertion about the public name of the full production release. |
| Exact reach | 454926 exactly once at zero-based index 33,306 of 2,776,738 coordinates. Agrees with [NOAA NWPS station metadata](https://api.water.noaa.gov/nwps/v1/gauges/03277300) and the independent retrospective v3 crosswalk. |
| Nominal clocks | Reference 2022-07-28 00:00 UTC and valid 12:00 UTC, decoded from minutes since Unix epoch (27,649,440 and 27,650,160). Native text attributes agree. |
| Storage clock | 2022-07-28 01:45:14 UTC, 1 h 45 m 14 s after nominal initialization and 10 h 14 m 46 s before nominal valid time. Historical first availability, delivery to users, and operational decision time remain unverified. |
| Field schema | The native streamflow field is a packed integer vector on the exact reach dimension, declared in cubic meters per second. Its value arrays, observation outcomes, and funding fields were not read. |

A [2023 NOAA paper](https://repository.library.noaa.gov/view/noaa/66536) describes the 2021 v2.1 implementation; that does not override this file’s observed version attribute. The [NOAA modeling guide](https://water.noaa.gov/about/nwm) describes a short-range model initialized from Analysis and Assimilation. Whether this station contributed to this cycle is not established. The [USGS flood alert](https://water.usgs.gov/alerts/item_2022-07-29_09%3A35%3A12.html) documents damage to the original Whitesburg gauge. Prior expanded retrospective scoring excluded this event for inadequate common-day coverage; this archive gate does not reverse that exclusion.

## Reproduce

Download exactly the pinned generation above. Run `python inspect_metadata.py object.nc > actual.json` with Python 3 and the NetCDF C library; compare with `coordinates.json`. Two runs reproduced identical files. SHA-256 is checked before opening; only `feature_id`, `reference_time` and `time` are read. `object-get.headers` retains relevant response metadata. The binary stays in the public generation-pinned archive rather than duplicating it in Git.

## Next admissible test

Do not use this gate as model skill evidence. For a meaningful short-range forecast comparison, lock a separate roster of previously unused episodes, fixed issue cycles and lead, required observation coverage, and a persistence baseline based on gauge readings proven available by issue time. If baseline vintage cannot be authenticated, report a retrospective archived-model diagnostic only. Resolve cycle-specific assimilation membership or retain it as an explicit limitation; no substitution for failed observations, no tuning against the retrospective test windows, and no inference about FEMA obligations or human need.
