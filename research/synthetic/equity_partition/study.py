from fractions import Fraction
from itertools import product
import csv
import sys

DEMAND = (8, 4, 4)
PARTITIONS = {"atomic": ((0,), (1,), (2,)), "AB|C": ((0, 1), (2,)), "A|BC": ((0,), (1, 2))}

def vector(plan, partition):
    return tuple(sorted(Fraction(sum(plan[i] for i in group), sum(DEMAND[i] for i in group)) for group in partition))

def verify_with_cart(cap, stock, chosen):
    # Independent feasibility enumeration and integer rank keys with scale 24.
    whole = []
    for a in range(9):
        for b in range(cap + 1):
            for c in range(5):
                if a + b + c <= stock:
                    whole.append((a, b, c))
    ranks = {
        "atomic": lambda a,b,c: sorted((3*a, 6*b, 6*c)),
        "AB|C": lambda a,b,c: sorted((2*(a+b), 6*c)),
        "A|BC": lambda a,b,c: sorted((3*a, 3*(b+c))),
    }
    for n, key in ranks.items():
        score = lambda p: (key(*p), sum(p), tuple(-v for v in p))
        assert chosen[n] == max(whole, key=score)
    return len(whole)

def main():
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["B_capacity","stock","partition","A","B","C","tied","reported_min","atomic_min","atomic_second","total","false_50","feasible"])
    for cap, stock in product((0,1,2), (6,8,10)):
        plans = [x for x in product(range(9),range(cap+1),range(5)) if sum(x)<=stock]
        for x in plans:
            for partition in PARTITIONS.values():
                terms = [(sum(x[i] for i in g), sum(DEMAND[i] for i in g)) for g in partition]
                total = sum((Fraction(n,d)*d/sum(DEMAND) for n,d in terms), Fraction())
                assert total == Fraction(sum(x),16)
        chosen = {}
        for name, partition in PARTITIONS.items():
            score = lambda p: (vector(p,partition),sum(p))
            best = max(map(score,plans))
            ties = [p for p in plans if score(p)==best]
            x = chosen[name] = min(ties)
            atomic, observed = vector(x,PARTITIONS["atomic"]),vector(x,partition)
            w.writerow([cap,stock,name,*x,len(ties),observed[0],atomic[0],atomic[1],Fraction(sum(x),16),int(atomic[0]<Fraction(1,2)<=observed[0]),len(plans)])
        assert verify_with_cart(cap,stock,chosen)==len(plans)

if __name__=="__main__":
    main()
