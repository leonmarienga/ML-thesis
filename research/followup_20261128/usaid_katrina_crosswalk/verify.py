import csv
import pathlib

root = pathlib.Path(__file__).resolve().parent
def read(name):
    with (root / name).open(newline="") as f:
        return list(csv.DictReader(f))

claims = {x["claim"]:x for x in read("CLAIMS.csv")}
relation = read("CANDIDATES.csv")
assert len(claims) == 12 and len(relation) == 4
def same_key(x, y):
    k = ("exact_transaction_key", "evidence_key")
    return all(x[f] and y[f] and x[f] == y[f] for f in k)

auth = [x for x in claims.values() if x["stage"] == "recorded_initial_action"]
functions = [x for x in claims.values() if x["stage"] == "function"]
assert len(functions) == 4 and len(auth) == 3
assert not any(same_key(f, a) for f in functions for a in auth)
assert {x["function"] for x in relation} == {x["claim"] for x in functions}
assert {x["candidate_form"] for x in relation if x["status"] == "purpose_only"} == {"a01","a02","a03"}
assert sum(int(x["quantity"]) for x in auth) == 18294000
assert all(same_key(a,a) for a in auth)
assert not any(same_key(a,b) for a in auth for b in auth if a != b)

d, t, r = (claims[x] for x in ("dispatch_count","fema_truckload_testimony","fema_site_receipt_audit"))
assert d["quantity"] == t["quantity"] == "143"
assert d["stage"] != t["stage"] and d["scope"] != t["scope"]
assert not same_key(d,t) and r["quantity"] == ""
print("4 narrative functions; 3 purpose-only candidates; 0 exact report-to-transaction joins")
print("Two 143-truckload mentions; 0 verified paired destination counts")
print("Three initial records total $18.294M; 0 newly admitted final labels")
