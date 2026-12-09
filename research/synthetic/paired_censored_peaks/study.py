"""Run the fixed synthetic censored-peak design; Python 3 standard library only."""
import json
import random
import sys

def point_diff(y, low, responsive):
    return abs(low-y) - abs(responsive-y)

def paired_row(lo, hi, low, responsive):
    # Difference is monotonic (or constant), with a constant upper tail.
    corners = [point_diff(lo, low, responsive),
               point_diff(hi if hi is not None else max(lo, low, responsive),
                          low, responsive)]
    return min(corners), max(corners)

def sign(lo, hi):
    return "responsive" if lo > 0 else "low" if hi < 0 else "unresolved"

def study():
    rows = []
    for seed in (23, 59, 101, 173):
        rng = random.Random(seed)
        cases = [(rng.randrange(3, 18), rng.randrange(0, 5), rng.randrange(-4, 5),
                  rng.randrange(8, 15), rng.randrange(2, 7)) for _ in range(12)]
        random_mask = set(rng.sample(range(12), 5))
        for coef in (2, 1, 0):
            source = []
            for f, w, shock, early_gap, late_gap in cases:
                low = 2 + f + w
                excessive = max(f-8, 0)
                responsive = low + 2*excessive
                peak = low + coef*excessive + shock
                source.append((peak, low, responsive, early_gap, late_gap))
            severe = set(sorted(range(12), key=lambda i: (-source[i][0], i))[:5])
            for mechanism, mask in (("complete", set()), ("random", random_mask),
                                    ("severity", severe)):
                for reading in (("exact",) if not mask else ("none", "early", "late")):
                    data = []
                    for i, (peak, a, b, gap_e, gap_l) in enumerate(source):
                        if i not in mask:
                            lo = hi = peak
                        else:
                            hi = None
                            lo = (max(0, peak-gap_e) if reading == "early" else
                                  max(0, peak-gap_l) if reading == "late" else 0)
                        delta = paired_row(lo, hi, a, b)
                        data.append(dict(episode=i, L=a, R=b, latent=peak,
                                         lower=lo, upper=hi, bound=delta))
                    paired_lo, paired_hi = map(sum, zip(*(d["bound"] for d in data)))
                    oracle = sum(point_diff(d["latent"], d["L"], d["R"]) for d in data)
                    complete = sum(point_diff(d["latent"], d["L"], d["R"]) for d in data
                                   if d["upper"] is not None)
                    assert paired_lo <= oracle <= paired_hi
                    rows.append(dict(seed=seed, coefficient=coef, mechanism=mechanism,
                                     reading=reading, n=12, n_exact=12-len(mask),
                                     bound_sum=[paired_lo, paired_hi], oracle_sum=oracle,
                                     complete_case_sum=complete,
                                     robust_sign=sign(paired_lo, paired_hi),
                                     oracle_sign=sign(oracle, oracle),
                                     complete_case_sign=sign(complete, complete), episodes=data))
    return rows

if __name__ == "__main__":
    for world in study():
        print(json.dumps(world, sort_keys=True, separators=(",", ":")))
