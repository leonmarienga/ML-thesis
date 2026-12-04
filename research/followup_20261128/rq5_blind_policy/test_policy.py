import json
import unittest
import run

class PolicyBoundary(unittest.TestCase):
    def setUp(self):
        self.card=json.loads(run.CARDS.read_bytes())[0]

    def test_no_realization_field(self):
        with self.assertRaises(ValueError):
            run.choose({**self.card, "realized_arrival_bp":[10000,0]},8,"point")

    def test_reject_reversed_band(self):
        with self.assertRaises(ValueError):
            run.choose({**self.card, "lower":[10000,0]},8,"interval")

    def test_no_future_card_lookahead(self):
        trace=run.trajectory([self.card],["point"])
        later={**self.card,"need":[20,20],"route":[1,1]}
        self.assertEqual(trace,run.trajectory([self.card,later],["point","point"])[:1])

    def test_stock_closed_routes_and_empty(self):
        self.assertEqual(run.choose({**self.card,"route":[0,0]},8,"interval"),(0,0))
        self.assertEqual(run.choose(self.card,0,"point"),(0,0))

if __name__=="__main__":
    unittest.main()
