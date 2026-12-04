from itertools import product
from fractions import Fraction
import unittest
from arm_replay import ARMS, DEFINITIONS, FIXTURE, process, replay

class Tests(unittest.TestCase):
    def test_independent_reference(self):
        # Independent formulas for this microcase: no call to shared score in the oracle.
        packets = (
            ((4, 4), (4, 4), 6, (Fraction(1), Fraction(1, 2))),
            ((4, 4), (4, 0), 6, (Fraction(1), Fraction(1))),
            ((2, 2), (2, 2), 6, (Fraction(1), Fraction(1))),
        )
        plans = list(product(range(5), repeat=2))
        all_events = list(product(plans, repeat=3))
        for arm in ARMS:
            prefix = FIXTURE[arm][0][:-2]
            for sequence in all_events:
                outcomes = process(arm, tuple(prefix + ("final", q) for q in sequence))
                stock = 6
                for (need, route, handling, arrival), q, observed in zip(packets, sequence, outcomes):
                    delivered = tuple(x * y for x, y in zip(q, arrival))
                    accepted = (sum(q) <= min(stock, handling)
                                and all(x <= y for x, y in zip(q, route))
                                and all(x <= y for x, y in zip(delivered, need)))
                    self.assertEqual(observed["feasible"], accepted)
                    self.assertEqual(observed["stock_before"], [stock])
                    if accepted:
                        stock -= sum(q)
                    self.assertEqual(observed["stock_after"], [stock])
                    target = min(x / y for x, y in zip(delivered, need)) if accepted else 0
                    self.assertEqual(Fraction(*observed["primary"]), target)
                    if accepted:
                        self.assertEqual(Fraction(*observed["weighted_delivered"]), sum(delivered))
                    else:
                        self.assertIsNone(observed["weighted_delivered"])

    def test_missing_zero_and_infeasible_distinct(self):
        rows = replay()["regimes"]
        self.assertIsNone(rows["hybrid"][2]["primary"])
        self.assertEqual(rows["hybrid"][2]["stock_after"], [2])
        self.assertFalse(rows["hybrid"][1]["feasible"])
        self.assertEqual(rows["hybrid"][1]["reasons"], ["route"])
        self.assertTrue(rows["unaided"][1]["feasible"])
        self.assertEqual(rows["unaided"][1]["primary"], [0, 1])
        self.assertEqual(rows["unaided"][1]["weighted_delivered"], [1, 1])
        self.assertEqual(rows["unaided"][0]["stock_after"], [3])
        self.assertEqual(rows["unaided"][0]["weighted_delivered"], [2, 1])

    def test_hybrid_changes_do_not_leak(self):
        changed = dict(FIXTURE)
        changed["hybrid"] = (("draft", "advice", "final", (0, 0)),) + FIXTURE["hybrid"][1:]
        before, after = replay()["regimes"], replay(changed)["regimes"]
        for arm in ("unaided", "independent_ai"):
            self.assertEqual(before[arm], after[arm])
        self.assertNotEqual(before["hybrid"][1]["stock_before"], after["hybrid"][1]["stock_before"])
        self.assertEqual(len({tuple(r["common_case_sha256"] for r in before[arm]) for arm in ARMS}), 1)

    def test_refuses_reversed_order_extra_prompt_and_missing_with_plan(self):
        for arm, event in [
            ("hybrid", ("advice", "draft", "final", (1, 1))),
            ("unaided", ("draft", "advice", "final", (1, 1))),
            ("independent_ai", ("draft", "model", "final", (1, 1))),
            ("hybrid", ("draft", "advice", "missing", (1, 1))),
        ]:
            with self.subTest(arm=arm, event=event), self.assertRaises(ValueError):
                process(arm, (event,) + FIXTURE[arm][1:])
        with self.assertRaises(ValueError):
            process("hybrid", ())
        with self.assertRaises(ValueError):
            replay({"hybrid": FIXTURE["hybrid"]})

if __name__ == "__main__":
    unittest.main()
