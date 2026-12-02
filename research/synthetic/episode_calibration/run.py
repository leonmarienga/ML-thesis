import csv
from fractions import Fraction as F
from math import comb
import sys

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["episodes", "stress_p", "ordinary_rows", "stress_rows", "method",
                 "min_stress_nonzero_threshold", "prob_zero_threshold", "episode_coverage"])
for n in (9, 19):
    for p in (F(1, 10), F(3, 10), F(1, 2)):
        for low, high in ((1, 1), (5, 5), (5, 1), (1, 5)):
            for method, a, b in (("row", low, high), ("episode_max", 1, 1)):
                # Threshold is zero iff the count of zero scores reaches the rank.
                zero = []
                for h in range(n + 1):
                    zeros = (n - h) * a
                    m = zeros + h * b
                    zero.append(10 * zeros >= 9 * (m + 1))
                prob_zero = sum((F(comb(n, h)) * p**h * (1-p)**(n-h)
                                 for h, is_zero in enumerate(zero) if is_zero), F(0))
                writer.writerow([n, p, low, high, method, zero.index(False),
                                 prob_zero, 1 - p * prob_zero])
