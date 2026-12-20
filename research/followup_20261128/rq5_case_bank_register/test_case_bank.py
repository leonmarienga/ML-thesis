"""Black-box CLI tests, with a separate matrix/transition-count oracle."""
import copy
import itertools
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTER = json.loads((HERE / "fictional_register.json").read_text())
DIGEST = "1af7953592412cbe9ca5ada6b007bedad7c9c835d19d0583066e8e27f00950ea"


def cli(path, *args):
    return subprocess.run([sys.executable, str(HERE / "case_bank.py"), str(path), *args],
                          check=False, capture_output=True, text=True)


class TestCaseBank(unittest.TestCase):
    def test_pinned_receipt(self):
        r = cli(HERE / "fictional_register.json", "--digest", DIGEST)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, (HERE / "verified_receipt.json").read_text())

    def test_independent_matrix_and_edges(self):
        for arm in ("scripted_unaided", "scripted_hybrid"):
            raw = [r["ordered_case_ids"] for r in REGISTER["scripted_slots"]
                   if r["arm"] == arm]
            cases = {"r_a", "r_b", "r_c", "r_d"}
            self.assertEqual(len(raw), 4)
            for column in zip(*raw, strict=True):
                self.assertEqual(set(column), cases)
            for src, dest in itertools.permutations(cases, 2):
                self.assertEqual(sum(row[pos:pos+2] == [src, dest]
                                     for row in raw for pos in range(3)), 1)
        self.assertEqual(sorted(r["case_id"] for r in REGISTER["ai_replays"]),
                         ["r_a", "r_b", "r_c", "r_d"])

    def rejects(self, tag, mutate, message):
        data = copy.deepcopy(REGISTER)
        mutate(data)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text(json.dumps(data))
            r = cli(p)
        self.assertEqual(r.returncode, 2, (tag, r.stderr))
        self.assertIn(message, r.stderr, tag)
        self.assertFalse(r.stdout, tag)

    def test_cross_split_and_family_duplicates(self):
        self.rejects("sibling", lambda x: x["scenarios"][3].update(family_id="cal_a"),
                     "lineage crosses splits")
        self.rejects("family reuse", lambda x: x["scenarios"][4].update(family_id="eval_a"),
                     "multiple cases from one rehearsal lineage")

    def test_case_mismatch_and_crossover_slot(self):
        self.rejects("case absent",
                     lambda x: x["scripted_slots"][0]["ordered_case_ids"].pop(),
                     "common case bank once")
        self.rejects("crossover",
                     lambda x: x["scripted_slots"][1].update(slot_id="s1x"),
                     "reused scripted slot")

    def test_order_and_position_bias(self):
        self.rejects("order",
                     lambda x: x["scripted_slots"][0]["ordered_case_ids"].reverse(),
                     "order differs across arms")
        self.rejects("one order only",
                     lambda x: [s.update(ordered_case_ids=["r_a", "r_b", "r_c", "r_d"])
                                for s in x["scripted_slots"]],
                     "case-position cells")

    def test_cyclic_square_balances_positions_but_not_adjacency(self):
        def cyclic(data):
            c = ["r_a", "r_b", "r_c", "r_d"]
            for j, row in enumerate(data["scripted_slots"]):
                k = j // 2
                row["ordered_case_ids"] = c[k:] + c[:k]
        self.rejects("cyclic", cyclic, "adjacent case pairs")

    def test_comparator_duplicates_missing_and_mixed(self):
        self.rejects("missing", lambda x: x["ai_replays"].pop(), "one replay per common case")
        self.rejects("duplicated",
                     lambda x: x["ai_replays"].append(x["ai_replays"][0]),
                     "one replay per common case")
        self.rejects("participant-linked", lambda x: x["ai_replays"][0].update(slot_id="s1x"),
                     "never participant-scoped")
        self.rejects("controller drift",
                     lambda x: x["ai_replays"][0].update(controller_id="drift"),
                     "mixed or unregistered AI controller")

    def test_stateful_blocks_refused(self):
        self.rejects("shared inventory",
                     lambda x: x.update(decision_state="inventory_carries_between_cases"),
                     "independently reset cases")

    def test_stray_fields_and_duplicate_keys_refused(self):
        self.rejects("register outcome field", lambda x: x.update(outcomes=[]),
                     "unexpected register fields")
        self.rejects("scenario outcome field", lambda x: x["scenarios"][0].update(outcome=0),
                     "unexpected scenario fields")
        self.rejects("slot outcome field", lambda x: x["scripted_slots"][0].update(outcome=0),
                     "unexpected slot fields")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "duplicate.json"
            p.write_text('{"a":null,"a":null}')
            r = cli(p)
            self.assertEqual(r.returncode, 2)
            self.assertIn("duplicate JSON key", r.stderr)

    def test_wrong_digest(self):
        r = cli(HERE / "fictional_register.json", "--digest", "0" * 64)
        self.assertEqual(r.returncode, 2)
        self.assertIn("register digest mismatch", r.stderr)


if __name__ == "__main__":
    unittest.main()
