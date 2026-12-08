"""Check typed public claims; counterexamples use fictional units only."""
import csv
from pathlib import Path
from fractions import Fraction
import json

with Path(__file__).with_name("evidence.tsv").open() as f:
    records = list(csv.DictReader(f, delimiter="\t"))
r = {x["id"]: x for x in records}
assert len(r) == len(records) == 9
v = {k: int(x["value"]) for k,x in r.items()}
for a,b in (("scf_total","scf_inactive"),("fema_closed","fema_pending"),
            ("volunteers","tier3"),("volunteers","tier4")):
    assert all(r[a][k] == r[b][k] for k in ("unit","scope","as_of","pdf_page"))
assert v["tier3"]+v["tier4"] == v["volunteers"]
assert v["fema_closed"]+v["fema_pending"] == 100
assert 0 < v["scf_inactive"] < v["scf_total"]
ratio = Fraction(v["scf_inactive"], v["scf_total"])
assert 12 < ratio*100 < 13
assert not any(x["kind"] in {"signed_deobligation","signed_transaction"} for x in records)
assert r["scf_inactive"]["scope"] != r["fema_closed"]["scope"]
assert r["scf_inactive"]["as_of"] != r["fema_closed"]["as_of"]

# Same 20 assignments, 17 closed, and 200 starting fictional credits;
# closed assignments may use all, or only half, of their original obligations.
closed = set(range(17))
initial = [10]*20
examples = []
for spent_when_closed in (10,5):
    spent = [spent_when_closed if i in closed else 0 for i in range(20)]
    delta = [spent[i]-initial[i] if i in closed else 0 for i in range(20)]
    assert all(d <= 0 for d in delta) and Fraction(len(closed),20) == Fraction(85,100)
    examples.append({"closed_assignments":len(closed), "assignments":len(initial),
                     "initial_total":sum(initial),"signed_delta":sum(delta)})
assert [x["signed_delta"] for x in examples] == [0,-85]
print(json.dumps(dict(source_rows=len(r), rounded_inactive_to_total_ratio=str(ratio),
                      fictional_counterexamples=examples, admitted_label_rows=0),
                 indent=2, sort_keys=True))
