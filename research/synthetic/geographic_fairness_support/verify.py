from csv import DictReader
from fractions import Fraction
from itertools import product

SCALE = 2520
ARMS = ("site", "12|34", "13|24", "14|23", "all_pairings")


def rows(name):
    with open(name, encoding="utf-8", newline="") as f:
        return list(DictReader(f))


def scores(a, b, c, d):
    site = min(840*a, 504*b, 630*c, 630*d)
    group1 = min(315*(a+b), 315*(c+d))
    group2 = min(360*(a+c), 280*(b+d))
    group3 = min(360*(a+d), 280*(b+c))
    return dict(zip(ARMS, (site, group1, group2, group3, min(group1, group2, group3))))


def main():
    roster = {v: scores(*v) for v in product(range(4),range(6),range(5),range(5))
              if sum(v) == 8 and v[0] <= 4 and v[3] <= 4}
    observed = rows("VECTORS.csv")
    assert len(observed) == len(roster)
    assert {tuple(int(r[f"s{i}"]) for i in range(1,5)): {k:Fraction(r[k])*SCALE for k in ARMS}
            for r in observed} == roster
    optima = rows("OPTIMA.csv")
    assert len(optima) == 10
    assert {(r["guard"], r["objective"]) for r in optima} == set(product(("0","2/5"), ARMS))
    for r in optima:
        order = sorted((q[r["objective"]], q["site"], v) for v,q in roster.items()
                       if q["site"] >= Fraction(r["guard"])*SCALE)
        best = order[-1][0]
        tied = [row for row in order if row[0] == best]
        assert len(order) == int(r["feasible"]) and len(tied) == int(r["ties"])
        assert best == Fraction(r["optimum"])*SCALE
        assert tied[0][1] == Fraction(r["worst_site_low"])*SCALE
        assert tied[-1][1] == Fraction(r["worst_site_high"])*SCALE
        assert tied[0][2] == tuple(int(r[f"w{i}"]) for i in range(1,5))
        assert sum(0 in v for _,_,v in tied) == int(r["zero_site_ties"])
    print(f"Verified {len(roster)} receipt vectors, {len(roster)*5} exact scores, and {len(optima)} optimum rows.")


if __name__ == "__main__":
    main()
