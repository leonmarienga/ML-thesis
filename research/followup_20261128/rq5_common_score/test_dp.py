"""Cross-check the factorized solver against existing exhaustive microcase oracle."""
from fractions import Fraction
from random import Random
import unittest
from dp_comparator import Limits, solve
from exact_comparator import exact_comparator
from score_dispatch import Case
from test_score import BASE, altered

def generated():
    rng=Random(2901)
    for _ in range(60):
        r=rng.choice((1,2,3)); m=rng.choice((1,2,3))
        n=[[rng.randrange(3) for _ in range(m)] for _ in range(r)]
        if not any(map(any,n)): n[-1][-1]=1
        yield dict(need=n,stock=[rng.randrange(4) for _ in range(r)],route=[rng.randrange(7) for _ in range(m)],
                   handling=rng.randrange(9),cargo=[rng.randint(1,3) for _ in range(r)],volume=[rng.randint(1,3) for _ in range(r)],
                   weight=[rng.randint(1,4) for _ in range(r)],
                   arrival_bp=[[rng.choice((0,2500,5000,7500,10000)) for _ in range(m)] for _ in range(r)])

def large():
    return Case.from_dict(dict(need=[[4]*8,[4]*8,[4]*8],stock=[14,14,14],route=[6]*8,handling=48,
                  cargo=[1,1,1],volume=[1,1,1],weight=[1,1,1],arrival_bp=[[10_000]*8 for _ in range(3)]))

class DPTests(unittest.TestCase):
    def test_small_oracle(self):
        for raw in [BASE,altered(route=[0,4]),altered(need=[[0,1],[0,2]]),altered(stock=[0,0]),
                    altered(arrival_bp=[[0,10000],[5000,2500]]),
                    altered(cargo=[3,1],volume=[1,4],weight=[1,3]),*generated()]:
            c=Case.from_dict(raw)
            a=exact_comparator(c); b=solve(c)
            self.assertEqual(b["score"],a["score"])
            self.assertEqual(b["submission"],a["submission"])

    def test_large_bound(self):
        c=large()
        a=solve(c)
        # There are 42 full-arrival units for 96 demand. An integer
        # service floor above 5/12 would need 6 units in all eight zones.
        expected=Fraction(5,12)
        self.assertEqual(Fraction(*a["score"]["primary"]),expected)
        self.assertEqual(a["score"]["weighted_delivered"],[42,1])
        witness=[[1 if j in (2*i,2*i+1) else 2 for j in range(8)] for i in range(3)]
        self.assertEqual([sum(row) for row in witness],[14]*3)
        delivered=list(map(sum,zip(*witness)))
        self.assertEqual(sorted(delivered),[5]*6+[6]*2)
        self.assertTrue(all(0<=n<=4 for row in witness for n in row))
        self.assertLessEqual(sum(delivered),48)
        self.assertTrue(all(n<=6 for n in delivered))
        self.assertGreater(a["naive_grid_total"],50_000)
        with self.assertRaisesRegex(ValueError,"enumeration|limit exceeded"):
            exact_comparator(c)

    def test_limits(self):
        c=Case.from_dict(BASE)
        for k in ("local_grid","transitions","states"):
            with self.assertRaisesRegex(ValueError,"limit exceeded"):
                solve(c,Limits(**{k:1}))
        with self.assertRaises(ValueError):
            solve(c,Limits(transitions=True))

if __name__=="__main__":
    unittest.main()
