"""Recompute predictions and losses independently without importing the runner."""
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from itertools import product


def data(name):
    with open(name, encoding="utf-8", newline="") as file:
        return list(DictReader(file))


def main():
    cells = {(int(x["stage"]), int(x["row"]), int(x["col"])): x for x in data("CELLS.csv")}
    expected_keys = set(product((2, 3, 5), range(3), (3, 4)))
    assert len(data("CELLS.csv")) == len(cells) == 18 and cells.keys() == expected_keys
    levels = {(0, 3): 1, (0, 4): 2, (1, 3): 1, (1, 4): 2, (2, 3): 1, (2, 4): 3}
    laws = {"opposed": {(0, 0): 8, (0, 1): 4, (1, 0): 4, (1, 1): 0},
            "independent": {(0, 0): 9, (0, 1): 3, (1, 0): 3, (1, 1): 1},
            "coincident": {(0, 0): 12, (0, 1): 0, (1, 0): 0, (1, 1): 4}}
    total = Counter()
    for (stage, i, j), rec in cells.items():
        h = levels[i, j]
        truth = {(g, p): int((h < stage and (g or stage > 4)) or (p and h < 3))
                 for g, p in laws["independent"]}
        for (g, p), wet in truth.items():
            assert int(rec[f"wet{g}{p}"]) == wet
        q = {name: F(sum(weights[k] * truth[k] for k in weights), 16)
             for name, weights in laws.items()}
        p = {"elevation_only": F(h < stage), "closed_connectivity": F(h < stage and stage > 4),
             "independent_union": q["independent"]}
        for short, pred in zip(("elevation", "closed", "union"), p.values()):
            assert F(rec[short]) == pred
        assert F(rec["min"]) == min(q.values()) and F(rec["max"]) == max(q.values())
        for name, weights in laws.items():
            assert q[name] == F(rec[name])
            assert sum(weights.values()) == 16
            assert sum(count for (g, _), count in weights.items() if g) == 4
            assert sum(count for (_, p0), count in weights.items() if p0) == 4
            for state, copies in weights.items():
                for _ in range(copies):
                    wet = truth[state]
                    for arm, pred in p.items():
                        flag = pred >= F(1, 2)
                        total[name, arm, "brier"] += (pred - wet)**2 / 288
                        total[name, arm, "wet_misses_per_map"] += F(wet and not flag, 48)
                        total[name, arm, "false_wets_per_map"] += F(not wet and flag, 48)
    scores = data("SCORES.csv")
    assert len(scores) == 9 and len({(x["regime"], x["arm"]) for x in scores}) == 9
    for row in scores:
        for m in ("brier", "wet_misses_per_map", "false_wets_per_map"):
            assert F(row[m]) == total[row["regime"], row["arm"], m]
    print("Verified 18 stage-cell keys, 864 weighted state replicas and 27 aggregate metrics.")


if __name__ == "__main__":
    main()
