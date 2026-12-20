"""Validate an explicitly fictional, participant-free RQ5 rehearsal."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ARMS = {"scripted_unaided", "scripted_hybrid"}
CONTROLLER = "fictional-fixture-controller-v1"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def exact_fields(obj, fields, label):
    check(isinstance(obj, dict) and obj.keys() == fields, f"unexpected {label} fields")


def unique_json_object(pairs):
    obj = dict(pairs)
    check(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def validate(register):
    exact_fields(register, {"scope", "decision_state", "scenarios",
                            "scripted_slots", "ai_replays"}, "register")
    check(register["scope"] == "fictional_design_rehearsal_only", "invalid scope")
    check(register["decision_state"] == "fresh_reset_per_case",
          "case-keyed AI is defined only for independently reset cases")
    roster = register["scenarios"]
    for row in roster:
        exact_fields(row, {"case_id", "family_id", "split"}, "scenario")
    case_ids = [row["case_id"] for row in roster]
    check(len(case_ids) == len(set(case_ids)), "duplicate case ID")
    families = defaultdict(set)
    for row in roster:
        check(row["family_id"] and row["split"] in {"calibration", "rehearsal"},
              "invalid family/split")
        families[row["family_id"]].add(row["split"])
    check(all(len(splits) == 1 for splits in families.values()), "lineage crosses splits")
    check(any(splits == {"calibration"} for splits in families.values()),
          "missing calibration partition")
    eval_rows = [row for row in roster if row["split"] == "rehearsal"]
    valid_cases = {row["case_id"] for row in eval_rows}
    check(len(valid_cases) >= 2, "insufficient case bank")
    check(len({row["family_id"] for row in eval_rows}) == len(eval_rows),
          "multiple cases from one rehearsal lineage")

    slots = register["scripted_slots"]
    for row in slots:
        exact_fields(row, {"slot_id", "pair_id", "arm", "ordered_case_ids"}, "slot")
    check(len({row["slot_id"] for row in slots}) == len(slots), "reused scripted slot")
    pairs = defaultdict(list)
    positions = defaultdict(Counter)
    adjacency = defaultdict(Counter)
    for row in slots:
        arm, sequence = row["arm"], row["ordered_case_ids"]
        check(arm in ARMS, "invalid scripted arm")
        check(len(sequence) == len(valid_cases) and set(sequence) == valid_cases,
              "scripted slot does not receive the common case bank once")
        pairs[row["pair_id"]].append((arm, tuple(sequence)))
        positions[arm].update(enumerate(sequence, start=1))
        adjacency[arm].update(zip(sequence, sequence[1:]))
    check(set(positions) == ARMS, "missing scripted arm")
    for pair in pairs.values():
        check(len(pair) == 2 and {arm for arm, _ in pair} == ARMS,
              "pair has no independent slot for each arm")
        check(pair[0][1] == pair[1][1], "case order differs across arms within pair")
    for cells in positions.values():
        check(len(cells) == len(valid_cases) ** 2 and len(set(cells.values())) == 1,
              "case-position cells not counterbalanced within arm")
    for edges in adjacency.values():
        check(len(edges) == len(valid_cases) * (len(valid_cases) - 1)
              and len(set(edges.values())) == 1,
              "directed adjacent case pairs not counterbalanced within arm")

    ai = register["ai_replays"]
    check(all(set(row) == {"case_id", "controller_id"} for row in ai),
          "AI replay is case-scoped, never participant-scoped")
    check(all(row["controller_id"] == CONTROLLER for row in ai),
          "mixed or unregistered AI controller")
    replay_counts = Counter(row["case_id"] for row in ai)
    check(replay_counts == Counter({case: 1 for case in valid_cases}),
          "AI requires one replay per common case; no missing or duplicated case")
    return {
        "scope": register["scope"],
        "calibration_cases": len(roster) - len(eval_rows),
        "common_cases": len(eval_rows),
        "independent_rehearsal_lineages": len(eval_rows),
        "scripted_pairs": len(pairs),
        "scripted_slots": len(slots),
        "scripted_case_exposures": len(slots) * len(eval_rows),
        "case_position_cells_per_arm": len(eval_rows) ** 2,
        "directed_adjacent_pairs_per_arm": len(eval_rows) * (len(eval_rows) - 1),
        "ai_case_replay_slots": len(ai),
        "scores_generated": False,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("register", type=Path)
    p.add_argument("--digest", help="Optional pinned SHA-256 for the register bytes")
    args = p.parse_args()
    try:
        raw = args.register.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        check(args.digest is None or digest == args.digest, "register digest mismatch")
        result = validate(json.loads(raw, object_pairs_hook=unique_json_object))
    except (OSError, KeyError, ValueError, TypeError) as error:
        p.exit(2, f"REFUSED: {error}\n")
    print(json.dumps({"register_sha256": digest, **result}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
