"""Enumerate the registered terrain and observation laws without sampling."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HEIGHTS = ((0, 1, 4, 1, 2), (0, 1, 4, 1, 2), (0, 2, 4, 1, 3))
CELLS = tuple(product(range(3), (3, 4)))
STAGES = (2, 3, 5)
JOINT = {"opposed": F(0), "independent": F(1, 16), "coincident": F(1, 4)}
STATES = tuple(product((False, True), repeat=2))


def law(joint):
    return (F(1, 2) + joint, F(1, 4) - joint, F(1, 4) - joint, joint)


def river(stage, gate):
    seen = {(r, 0) for r in range(3)}
    pending = list(seen)
    while pending:
        r, c = pending.pop()
        for a, b in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= a < 3 and 0 <= b < 5 and (a, b) not in seen:
                if (1 if gate and (a, b) == (1, 2) else HEIGHTS[a][b]) < stage:
                    seen.add((a, b))
                    pending.append((a, b))
    return seen


def wet(stage, cell, gate, pond):
    return cell in river(stage, gate) or (pond and HEIGHTS[cell[0]][cell[1]] < 3)


def write(filename, header, rows):
    with Path(filename).open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    ledger = []
    aggregate = {}
    for stage, (r, c) in product(STAGES, CELLS):
        outcomes = [int(wet(stage, (r, c), *state)) for state in STATES]
        q = {key: sum(w * v for w, v in zip(law(j), outcomes))
             for key, j in JOINT.items()}
        p = {"elevation_only": F(HEIGHTS[r][c] < stage),
             "closed_connectivity": F((r, c) in river(stage, False)),
             "independent_union": q["independent"]}
        ledger.append((stage, r, c, *outcomes, *p.values(), *q.values(), min(q.values()), max(q.values())))
        for regime, mass in q.items():
            for arm, pred in p.items():
                a = aggregate.setdefault((regime, arm), [F(0), F(0), F(0)])
                a[0] += (mass * (1 - pred)**2 + (1 - mass) * pred**2) / 18
                a[1] += mass * (pred < F(1, 2)) / 3
                a[2] += (1 - mass) * (pred >= F(1, 2)) / 3
    write("CELLS.csv", ("stage", "row", "col", "wet00", "wet01", "wet10", "wet11",
                        "elevation", "closed", "union", *JOINT, "min", "max"), ledger)
    write("SCORES.csv", ("regime", "arm", "brier", "wet_misses_per_map", "false_wets_per_map"),
          ((*key, *value) for key, value in aggregate.items()))


if __name__ == "__main__":
    main()
