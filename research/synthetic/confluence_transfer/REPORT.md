# Fictional tributary routing: transfer helps small samples, but misses some shifted peaks

**Fictional physics-informed transfer test; no field, funding or participant result.** We learned two travel-time mixing weights in a mass-conserving confluence, using simulated source episodes and small sets of local trace labels. This differs from a one-reservoir source offset: the prediction is a sum of two differently delayed tributary hydrographs. The code fits to noisy, clipped trace training labels and scores against new noiseless synthetic events. All learned weights are constrained and all supplied mass reaches the outlet within the eight bins. When a tributary's mass is understated, the model still conserves the supplied mass, which is not the true total.

The locked [protocol](PROTOCOL.md) crosses four and 16 local traces with two training designs. In the diverse design the starts are sampled separately, so they may still coincide by chance. Relative to the low-amplitude coincident design, both timing and the amount range differ; the experiment cannot isolate their separate effects. Both fit designs use nominal mechanisms. The reversed routing and omitted inputs are post-fit stress tests, not evidence the method adapts after seeing target-domain labels.

## Selected paired comparisons

Mean absolute peak error, fictional units. All 20 planned comparisons and all four policies are retained in [SUMMARY.csv](SUMMARY.csv).

| Local fit design and count | Held condition | Local-only | Source shrinkage |
| --- | --- | ---: | ---: |
| Coincident, 4 | Diverse forcing, nominal | 0.27466 | 0.02618 |
| Coincident, 4 | Diverse forcing, reversed routing | 0.42035 | 0.37909 |
| Diverse, 4 | Diverse forcing, local input understated | 0.34496 | 0.34587 |
| Diverse, 16 | Diverse forcing, nominal | 0.00000 | 0.00000 |
| Diverse, 16 | Diverse forcing, reversed routing | 0.37256 | 0.37256 |

Shrinkage was lower in 14 of the 20 fitted-design/size/held-setting comparisons, tied in five, and worse in one. It fails the preset non-inferiority screen. Source-only recovered the source weights exactly in all eight draws and was already exact nominally: these gains do not show improvement over a correctly specified source. Under reversed routing and four coincident fit traces, shrinkage lowered peak MAE but worsened mean trace MAE (0.32617 to 0.34689) and missed 53/64 rather than 51/64 synthetic alerts. The equal-split baseline had lower shifted peak MAE (0.34186) but missed all 64 alerts, so rank by peak MAE alone is inadequate. Coincident held rosters are low-amplitude and contain no alerts at the declared threshold; they cannot estimate sensitivity.

Where true local mass was 25% above the supplied input, all four methods had identical mean total-volume error (0.89380 units). No choice of travel weights can recover water missing from the inputs. With 16 diverse fit traces, shrinkage and local fitting selected the same coefficients in every draw. Future validation should separate input completeness from travel-time identification, and compare peak, trace and warning metrics on externally measured data. These stress tests offer no field calibration or operational threshold.

## Reproduction and integrity

```sh
sha256sum -c PROTOCOL.sha256
python -I -B run.py /path/to/new-run
cmp /path/to/new-run/draws.csv DRAW_RESULTS.csv
python -I -B verify.py . /path/to/new-summary.csv
cmp /path/to/new-summary.csv SUMMARY.csv
```

Two exact runs agreed across 640 policy/draw aggregate rows; the independent verifier recomputed every fitted pair by brute search and every score by direct mass convolution, checking the 81,920 paired policy-event evaluations. Within each draw the same held forcings are reused across treatment arms and counterfactuals; these are computations, not independent trials. The protocol was hashed locally before execution. No protected data or historical workbook was read. No model promoted.
