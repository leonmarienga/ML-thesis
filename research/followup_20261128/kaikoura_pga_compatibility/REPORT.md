# Kaikōura: processed API PGA and geometric-mean PGA are not interchangeable

**RQ2 source compatibility, one already examined event.** This follows the [two-event processed-API screen](../geonet_pga_source_gate/REPORT.md). It compares the 2016 Kaikōura response against GeoNet's [legacy downloadable flatfiles](https://www.geonet.org.nz/data/supplementary/nzsmdb), which distinguish geometric mean and the larger horizontal component. It does not treat records from the same earthquake and instruments as an independent model test.

## Comparison

Both legacy tables return 160 records for exact event ID `2016p858000` and UTC origin `2016-11-13T11:02:56.346Z`. Matching the two tables by record name gives 160 unique pairs. Of those, 150 match the processed API on station and instrument location under network NZ. Five fail the diagnostic coordinate tolerance of less than 0.001 degrees on each axis, leaving 145. This is an event/station-location match, not a byte match of the underlying component waveforms. All 160 legacy records have positive Vs30 and nonnegative Rjb and Rrup values, plus a zero S-trigger flag. That flag concerns whether the record begins after the P arrival; it is not a general assurance of quality. See the [flatfile documentation](https://static.geonet.org.nz/info/resources/applications_data/earthquake/strong_motion/Flatfiles_ColumnExplanation.pdf).

After converting [API percent-g](https://api.geonet.org.nz/) to g, compare to the two legacy PGA fields on the legacy acceleration scale. The relative discrepancy is absolute (API divided by legacy minus one). Tolerances are descriptive, not preregistered performance gates.

| Legacy reference | Within 1% | Within 5% | Median absolute relative discrepancy |
| --- | ---: | ---: | ---: |
| Geometric-mean PGA | 9/145 | 40/145 | 10.43% |
| Larger horizontal PGA | 19/145 | 71/145 | 5.23% |

The processed API field was closer on these aggregate checks to the larger-component field, but most measurements were not even within 1% of it. Processing, rounding and record differences can contribute. These results reject treating the summary as an exact interchangeable geometric-mean target. They do not establish the API's implementation from waveform processing, and do not imply a correction factor suitable for other events.

## Alternate archive identified without bulk download

University of Canterbury's [research deposit, version 2](https://doi.org/10.26021/canterburynz.30854846.v2) advertises a 2,918,129,786-byte zip, file ID 64317204, under CC BY 4.0. Bounded public HTTP range requests returned the ZIP central directory and its small README. The README notes that the file named `mod_ground_motion_im_table_rotd50_flat.csv` actually combines the RotD50 and geometric-mean NZGMDB 4.3 flatfiles. The directory identifies a 92,599,474-byte compressed CSV member. No CSV member, model weights, serialized objects or other outcomes from this archive were opened. No full-archive integrity check is claimed. The README identifies the [original NZGMDB 4.3 release](https://doi.org/10.17603/ds2-0gxc-j420), which is preferable when planning a fresh cohort, separating component definitions and temporal vintages, and checking release-specific waveform QA.

## Reproduction and scope

Retrieve the [legacy archive](https://static.geonet.org.nz/info/resources/applications_data/earthquake/strong_motion/Flatfiles.zip) and [Kaikōura API snapshot](https://api.geonet.org.nz/intensity/strong/processed/2016p858000). The script refuses input revisions other than the source hashes recorded in `summary.json`.

```sh
python check_kaikoura.py legacy.zip 2016p858000.json | cmp - summary.json
```

Credit: GeoNet and Earth Sciences New Zealand, [Van Houtte et al. (2017)](https://doi.org/10.5459/bnzsee.50.1.1-20) for the strong-motion database and [Kaiser et al. (2017)](https://doi.org/10.5459/bnzsee.50.1.39-49) for site characterization. University of Canterbury deposit metadata and extracted README were verified separately; the repository does not redistribute raw products. No new model fit, independent validation, decision-time proof, FEMA outcome, or change to frozen Track A/the FY2025 reservation/the delivered supervisor package.
