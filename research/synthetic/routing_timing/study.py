"""Finite fictional timing stress test. No external inputs or packages."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path

R = {"nominal": (1, 4, 1), "fast": (4, 1, 1), "slow": (1, 1, 4)}
LAGS = (1, 3, 5)
COSTS = (F(1, 5), F(2, 5), F(3, 5))
RULES = ("persistence", "lag3", "nominal_mix", "uniform_mix", "bounded", "oracle")
CASES = tuple(product((1, 2, 3), (12, 20, 28, 36), (5, 6), (0, 12, 20, 28)))

def hydrographs(row):
    t1, v1, t2, v2 = row
    outputs = []
    for lag in LAGS:
        q = [2] * 15
        for t, v in ((t1, v1), (t2, v2)):
            for offset, w in enumerate((1, 2, 1)):
                q[t + lag + offset] += (w * v) // 4
        assert sum(x - 2 for x in q) == v1 + v2
        outputs.append(q)
    return outputs

def prob(events, regime):
    return F(sum(x * y for x, y in zip(events, R[regime])), 6)

def run():
    here = Path(__file__).resolve().parent
    hydros = list(map(hydrographs, CASES))
    outcome = {h: [tuple(int(max(q[1:h + 1]) >= 12) for q in qs) for qs in hydros] for h in (6, 12)}
    with (here / "evaluation.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("horizon", "cost", "regime", "rule", "event_mass", "alert_fraction", "missed_mass", "loss", "oracle_excess"))
        for h, c, regime in product((6, 12), COSTS, R):
            totals = [[F(0), F(0), F(0), F(0)] for _ in RULES]
            for events in outcome[h]:
                p = prob(events, regime)
                forecasts = (F(0), F(events[1]), prob(events, "nominal"),
                             F(sum(events), 3), max(prob(events, r) for r in R), p)
                for t, fcast in zip(totals, forecasts):
                    call = int(fcast >= c)
                    miss = p * (1 - call)
                    t[0] += p
                    t[1] += call
                    t[2] += miss
                    t[3] += c * call + miss
            for rule, t in zip(RULES, totals):
                assert t[-1] >= totals[-1][-1]
                w.writerow((h, c, regime, rule, *(x / len(CASES) for x in t), (t[-1] - totals[-1][-1]) / len(CASES)))
    with (here / "diagnostics.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("case", "t1", "v1", "t2", "v2", "max_all_lag1", "max_all_lag3", "max_all_lag5", "event6_lag1", "event6_lag3", "event6_lag5", "event12_lag1", "event12_lag3", "event12_lag5"))
        for i, (row, qs, e6, e12) in enumerate(zip(CASES, hydros, outcome[6], outcome[12]), 1):
            w.writerow((i, *row, *map(max, qs), *e6, *e12))
    print("96 forcing configurations; 288 matched lag variants; exact mass conserved in all")
    print("108 evaluation rows; exact expected loss, alert fraction and missed mass")
    print(f"Lag-sensitive event configurations: H6={sum(len(set(e)) > 1 for e in outcome[6])}, H12={sum(len(set(e)) > 1 for e in outcome[12])}")
    print(f"Lag-sensitive full-hydrograph maxima: {sum(len(set(map(max, qs))) > 1 for qs in hydros)}")

if __name__ == "__main__":
    run()
