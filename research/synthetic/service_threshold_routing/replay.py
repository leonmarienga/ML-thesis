"""Exact synthetic service-threshold routing, no external inputs."""
from fractions import Fraction as F
import csv
import sys

def rows():
    for p, q in [(80, 70), (95, 95), (70, 60), (95, 55)]:
        lo, hi = max(0, p + q - 100), min(p, q)
        for j in range(lo, hi + 1):
            probs = (100 - p - q + j, p-j, q-j, j)
            for x in range(3):
                # Route A gets x crates for zone 1; route B gets its balance.
                arrivals = [(0,0), (x,2-x), (2-x,x), (2,2)]
                unmet = sum(w*(4-sum(a)) for w,a in zip(probs,arrivals))
                for t1, t2 in [(1,1),(2,1),(2,2)]:
                    z1 = sum(w for w,a in zip(probs,arrivals) if a[0]>=t1)
                    z2 = sum(w for w,a in zip(probs,arrivals) if a[1]>=t2)
                    both = sum(w for w,a in zip(probs,arrivals) if a[0]>=t1 and a[1]>=t2)
                    yield p,q,j,x,t1,t2,z1,z2,both,str(F(unmet,100))

if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("p q j x t1 t2 z1 z2 both unmet".split())
    writer.writerows(rows())
