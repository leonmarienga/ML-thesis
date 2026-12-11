from csv import writer
from fractions import Fraction as F
from itertools import product

DEMAND = (3, 5, 4, 4)
PARTITIONS = {
    "site": ((0,), (1,), (2,), (3,)),
    "12|34": ((0, 1), (2, 3)),
    "13|24": ((0, 2), (1, 3)),
    "14|23": ((0, 3), (1, 2)),
}
PARTITIONS["all_pairings"] = sum((PARTITIONS[k] for k in ("12|34", "13|24", "14|23")), ())


def score(v, groups):
    return min(F(sum(v[i] for i in g), sum(DEMAND[i] for i in g)) for g in groups)


def shipments(sites):
    for order in product(range(5), repeat=len(sites)):
        if sum(order) == 4:
            yield tuple(order[sites.index(i)] if i in sites else 0 for i in range(4))


def write(path, head, lines):
    with open(path, "w", encoding="utf-8", newline="") as stream:
        w = writer(stream, lineterminator="\n")
        w.writerow(head)
        w.writerows(lines)


def main():
    all_vectors = sorted({tuple(x + y for x, y in zip(left, right))
                          for left, right in product(shipments((0, 1, 2)), shipments((1, 2, 3)))
                          if all(x + y <= d for x, y, d in zip(left, right, DEMAND))})
    all_scores = {v: {arm: score(v, g) for arm, g in PARTITIONS.items()} for v in all_vectors}
    write("VECTORS.csv", ("s1", "s2", "s3", "s4", *PARTITIONS),
          ((*v, *all_scores[v].values()) for v in all_vectors))
    rows = []
    for guard in (F(0), F(2, 5)):
        eligible = [v for v in all_vectors if all_scores[v]["site"] >= guard]
        for arm in PARTITIONS:
            best = max(all_scores[v][arm] for v in eligible)
            tied = [v for v in eligible if all_scores[v][arm] == best]
            low = min(all_scores[v]["site"] for v in tied)
            high = max(all_scores[v]["site"] for v in tied)
            witness = min(v for v in tied if all_scores[v]["site"] == low)
            rows.append((guard, arm, len(eligible), best, len(tied), low, high,
                         sum(0 in v for v in tied), *witness))
    write("OPTIMA.csv", ("guard", "objective", "feasible", "optimum", "ties", "worst_site_low",
                        "worst_site_high", "zero_site_ties", "w1", "w2", "w3", "w4"), rows)


if __name__ == "__main__":
    main()
