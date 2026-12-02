import csv
from fractions import Fraction
from itertools import product
from math import ceil
from pathlib import Path

expected = {}
for n, p, sizes in product((9, 19), map(Fraction, ["0.1", "0.3", "0.5"]),
                            [(1, 1), (5, 5), (5, 1), (1, 5)]):
    # Repeatedly convolve the count law with the one-episode Bernoulli law.
    pmf = [Fraction(1)]
    for _ in range(n):
        pmf = [x*(1-p) + y*p for x, y in zip(pmf + [0], [0] + pmf)]
    assert sum(pmf) == 1
    for method in ("row", "episode_max"):
        thresholds = []
        cover = Fraction(0)
        for h, w in enumerate(pmf):
            a, b = sizes if method == "row" else (1, 1)
            # Materialize the full calibration multiset plus the infinite sentinel.
            ladder = sorted([1]*(h*b) + [0]*((n-h)*a)) + [float("inf")]
            t = ladder[ceil(Fraction(9*len(ladder), 10))-1]
            thresholds.append(t)
            cover += w * ((1-p)*int(t >= 0) + p*int(t >= 1))
        expected[(n, p, *sizes, method)] = (
            next(i for i,t in enumerate(thresholds) if t > 0),
            sum(w for w,t in zip(pmf, thresholds) if t == 0), cover)
with Path(__file__).with_name("RESULTS.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len(expected) == 48
for r in rows:
    key = (int(r["episodes"]), Fraction(r["stress_p"]), int(r["ordinary_rows"]),
           int(r["stress_rows"]), r["method"])
    assert expected.pop(key) == (int(r["min_stress_nonzero_threshold"]),
                                 Fraction(r["prob_zero_threshold"]), Fraction(r["episode_coverage"]))
assert not expected
print("48 exact rows matched: independent convolution and explicit sorted thresholds")
