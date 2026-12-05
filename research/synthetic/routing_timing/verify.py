"""Independent time-to-exceedance and integer-weight loss replay."""
import csv
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent
def rows(name):
    with (root / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

D = rows("diagnostics.csv")
assert len(D) == 96
shape = (0, 1, 2, 1, 0)
events = {6: [], 12: []}
seen = set()
for j, row in enumerate(D, 1):
    _, t, v, s, w, *recorded = map(int, row.values())
    assert int(row["case"]) == j
    assert (t, v, s, w) not in seen and t in range(1, 4) and v in (12, 20, 28, 36) and s in (5, 6) and w in (0, 12, 20, 28)
    seen.add((t, v, s, w))
    peak, first = [], []
    for d in (1, 3, 5):
        flow = tuple(8 + sum(volume * shape[min(4, max(0, k - a - d + 1))]
                             for a, volume in ((t, v), (s, w))) for k in range(1, 15))
        assert sum(flow) - 14 * 8 == 4 * (v + w)
        peak.append(max(flow) // 4)
        first.append(next((k for k, f in enumerate(flow, 1) if f >= 48), 99))
    result = peak[:]
    for h in events:
        e = tuple(int(k <= h) for k in first)
        events[h].append(e)
        result.extend(e)
    assert result == recorded
T = rows("evaluation.csv")
assert len(T) == 108 and len({tuple(list(r.values())[:4]) for r in T}) == 108
for row in T:
    h, c = int(row["horizon"]), Fraction(row["cost"])
    assert c in (Fraction(1,5), Fraction(2,5), Fraction(3,5))
    a, b = c.numerator, c.denominator
    s = {"fast": 0, "nominal": 1, "slow": 2}[row["regime"]]
    counts = [0] * 5
    for e in events[h]:
        by_shift = [sum(e) + 3*x for x in e]
        true = by_shift[s]
        forecast = {"persistence": 0, "lag3": 6*e[1], "nominal_mix": by_shift[1],
                    "uniform_mix": 2*sum(e), "bounded": max(by_shift), "oracle": true}[row["rule"]]
        alert = b * forecast >= 6 * a
        loss = 6*a if alert else b*true
        for i, value in enumerate((true, int(alert), 0 if alert else true, loss, loss - min(6*a, b*true))):
            counts[i] += value
    denominators = [576, 96, 576, 576*b, 576*b]
    for got, n, den in zip(list(row.values())[4:], counts, denominators):
        assert Fraction(got) == Fraction(n, den), row
print("Independent absolute-time convolution and integer decision loss agree on 96 diagnostics and all 108 evaluation rows.")
