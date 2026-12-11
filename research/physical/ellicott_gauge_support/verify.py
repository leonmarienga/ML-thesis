"""Reproduce the documentary paired contrast; no model fitting."""
from csv import DictReader
from fractions import Fraction
from pathlib import Path

with Path(__file__).with_name("REACHES.csv").open(newline="", encoding="utf-8") as file:
    rows = list(DictReader(file))
assert {r["station"] for r in rows} == {"01589017", "01589019", "01589021"}
assert len(rows) == 3
rain_2016, rain_2018 = 660, 656  # hundredths of an inch, point-gauge totals
rain_ratio = Fraction(rain_2018, rain_2016)
persistence_errors, scaled_errors = [], []
for r in rows:
    a, b = int(r["peak_2016_cfs"]), int(r["peak_2018_cfs"])
    assert 0 < a < b
    change = Fraction(b - a, a)
    persistence_errors.append(abs(b - a))
    scaled_errors.append(abs(b - rain_ratio * a))
    print(f'{r["station"]}: {100*float(change):.3f}%')
persist = Fraction(sum(persistence_errors), len(rows))
scaled = sum(scaled_errors) / len(rows)
# Independent aggregate shortcut valid here since every prediction underestimates.
a_sum = sum(int(r["peak_2016_cfs"]) for r in rows)
b_sum = sum(int(r["peak_2018_cfs"]) for r in rows)
assert scaled == Fraction(b_sum*rain_2016 - a_sum*rain_2018, 3*rain_2016)
assert persist == 1230
assert scaled - persist == Fraction(a_sum, 495)
print(f'point_rain_change={100*float(rain_ratio-1):.3f}%')
print(f'point_scaled_discharge_mae={float(scaled):.3f}cfs; unscaled_reach_anchor_mae={float(persist):.3f}cfs')
