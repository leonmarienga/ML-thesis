# RQ2: synthetic reservoir transfer helps when the mechanism matches and can hurt when it does not

**Scope:** new fictional physical-mechanism experiment. No authentic rivers, rainfall forecasts, participant data, FEMA records, or FY2025 outcomes were accessed. No candidate was promoted. This is not a new operational forecast result.

## Method

The [pre-execution protocol](PROTOCOL.md) compares a lagged-inflow/initial-storage regression trained on local labels with three alternatives: a source-only fit, a fit shrunk toward that source, and a training-only switch that accepts transfer if leave-one-episode-out MAE improves. Source pretraining uses 512 invented linear-reservoir episodes per seed. This is coefficient transfer, not synthetic augmentation of the held set or a learned real-river prior.

For each step, available water is the previous storage plus effective inflow. The simulator releases fraction 0.35, fraction 0.13 in a slower linear regime, or a storage-dependent fraction for the nonlinear regime. It subtracts that outflow before the next step. The forcing distribution is held fixed across regimes; this isolates mechanism mismatch rather than combining it with changes in storm distribution. Target labels for fitting have independent noise; held metrics target the noiseless latent simulation. Each of eight repeats uses 64 held episodes per regime, separate from source and local fitting. Four-episode training is nested inside 16; the two sample sizes use the same held episodes. Do not treat the two sizes as replication.

## Results

Mean episode trajectory MAE in normalized water units, rounded to five decimals:

| Mechanism | Local labeled episodes | Local only | Source only | Fixed transfer | Adaptive switch | Fixed transfer worse (of 8) | Adaptive let through harmful transfer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Matched linear | 4 | 0.04383 | 0.00013 | 0.00884 | 0.00884 | 0 | 0 |
| Matched linear | 16 | 0.02665 | 0.00013 | 0.00881 | 0.01098 | 0 | 0 |
| Slower linear | 4 | 0.04153 | 0.21303 | 0.14822 | 0.04153 | 8 | 0 |
| Slower linear | 16 | 0.02470 | 0.21303 | 0.07140 | 0.02470 | 8 | 0 |
| Nonlinear | 4 | 0.08423 | 0.12246 | 0.09558 | 0.08814 | 6 | 3 |
| Nonlinear | 16 | 0.06911 | 0.12246 | 0.07879 | 0.06911 | 7 | 0 |

In the matched regime, source-only is best, as expected when source and held truth use the same noiseless mechanism. This is a positive control, not evidence that synthetic pretraining dominates real training. In the slow regime, the local episode selector rejects all eight harmful fixed transfers at both sample sizes. In the four-episode nonlinear regime it accepts four transfers, three harmful; mean MAE rises about 4.65% over local-only, and peak magnitude error rises from 0.16122 to 0.20090. At 16 nonlinear episodes the switch declines all transfers, including one realization where fixed transfer would have helped. Thus the switch is not a safety guarantee and neither acceptance nor ablation establishes real-river benefit.

The generator conserves water. Regressions, however, are not hard-constrained. The ledger preserves any negative discharge and calculated excess cumulative discharge over available water, alongside peak timing and peak magnitude. Lower physical-violation metrics alone do not validate a predictor with poor trajectory accuracy. The experiment assumes known scripted effective rainfall and initial storage. It does not estimate treatment effects, forcing error, datum uncertainty, river-specific performance or fiscal consequences.

## Reproduction and follow-up

With CPython 3.12.14 and NumPy 2.3.5 on the tested Linux host (single BLAS thread):

```sh
sha256sum -c protocol.sha256
python experiment.py > ledger.csv
python summarize.py | cmp - summary.json
python verify.py
for i in matched_linear slow_linear nonlinear; do
    awk -F, -v k="$i" 'NR==1 || $2==k' ledger.csv | gzip -n -9 | cmp - "ledger_${i}.csv.gz"
done
```

The full ledger replay was byte-identical on this host. Independent explicit design rows, running water budget and augmented least-squares solve matched all 12,288 emitted rows and every switch (maximum absolute difference after output rounding 5.32e-13). The full uncompressed ledger SHA-256 is `46d4bceb4ac9f68615caa3d77f5ae350538739924b6a37ce0a98bb7ea43fe5e4`. Do not assume byte-identical BLAS results elsewhere.

**Thesis integration status:** tested research extension, not included in the current supervisor review ZIP. Add to RQ2 methods and results as a prior-mismatch falsification study, with the same-mechanism cell identified as a positive control. State in discussion that simulated pretraining with uncertain transfer remains exploratory. The next admission gate is an independent, episode-separated discharge cohort with matched units/datum, authentic rainfall forecast availability and baseline recession/peak skill; do not carry over the chosen prior weight or report this simulation as authentic validation.
