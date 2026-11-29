"""Constructive nonidentification example. All policies and values are scripted."""
import json

def rollout(actions, budget=10):
    rows = []
    for spend in actions:
        if not 0 <= spend <= budget:
            raise ValueError("infeasible spend")
        rows.append((budget, spend))
        budget -= spend
    return rows

def score(trajectory):
    return sum(i * spend for i, (_, spend) in enumerate(trajectory, 1))

def recommendation(block, opening):
    return min(opening, (7, 4)[block])

hybrid = rollout((6, 4))
drafts = (4, 3)
advice = tuple(recommendation(i, budget) for i, (budget, _) in enumerate(hybrid))
assert all(0 <= v <= b for v, (b, _) in zip(drafts, hybrid))
assert all(0 <= v <= b for v, (b, _) in zip(advice, hybrid))
try:
    rollout(advice)
except ValueError:
    pass
else:
    raise AssertionError("hybrid advice is not feasible when concatenated")

automated = rollout((recommendation(0, 10), recommendation(1, 3)))
unexposed_worlds = [rollout((4, 4)), rollout((4, 6))]
assert all(t[0][1] == drafts[0] for t in unexposed_worlds)
contrasts = [score(hybrid) - score(t) for t in unexposed_worlds]
assert contrasts == [2, -2]
assert sum(advice) == 11 and automated[1] == (3, 3)

print(json.dumps({
    "scope": "two-block scripted counterexample; no people, data or predictions",
    "block_fields": ["opening_budget", "allocation"],
    "hybrid_final_trajectory": hybrid,
    "hybrid_drafts": drafts,
    "recommendations_on_hybrid_state": advice,
    "standalone_automated_trajectory": automated,
    "standalone_unexposed_possible_trajectories": unexposed_worlds,
    "hybrid_minus_unexposed_weighted_score": contrasts,
    "first_block_observed_revision": hybrid[0][1] - drafts[0],
    "first_block_advice_effect_if_unadvised_second_look_is_4_or_6": [2, 0],
}, indent=2))
