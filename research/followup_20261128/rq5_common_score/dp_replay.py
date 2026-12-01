"""Emit deterministic evidence for the fixed large fixture and seeded cross-checks."""
from dp_comparator import solve
from test_dp import large, generated, Case
from exact_comparator import exact_comparator
import json
from dataclasses import asdict

mini=[]
for raw in generated():
    c=Case.from_dict(raw)
    a,b=exact_comparator(c),solve(c)
    if (a["score"],a["submission"])!=(b["score"],b["submission"]):
        raise RuntimeError("seeded cross-check mismatch")
    mini.append(b)
big=large()
print(json.dumps({"large":{"case":asdict(big),"result":solve(big)},
    "seeded":{"cases":len(mini),"seed":2901,
              "positive_primary":sum(x["score"]["primary"][0]>0 for x in mini),
              "positive_secondary":sum(x["score"]["weighted_delivered"][0]>0 for x in mini),
              "score_and_plan_agreements":len(mini)}},sort_keys=True,indent=2))
