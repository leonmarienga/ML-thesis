# %%
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from fractions import Fraction
from itertools import product
from pathlib import Path
import csv, hashlib, json

root = Path.cwd()
manifest = json.loads((root / "INPUTS.json").read_text())
expected = {"bounds.json","clocks.csv","forms.csv","claims.csv","candidates.csv",
            "receipt.csv","plans.json","restart.json","probe.csv"}
assert set(manifest) == expected
assert {p.name for p in (root / "inputs").iterdir()} == expected
raw = {}
for name, spec in sorted(manifest.items()):
    b = (root / "inputs" / name).read_bytes()
    assert len(b) == spec["bytes"], f"Integrity: {name}"
    assert hashlib.sha256(b).hexdigest() == spec["sha256"], f"Integrity: {name}"
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == spec["sha"], f"Git blob: {name}"
    raw[name] = b.decode("utf-8")
def table(name):
    return list(csv.DictReader(raw[name].splitlines()))
print(f"Verified {len(raw)} bundled public-transcription or fictional inputs; no network or embargo access.")
# %%
fixture = json.loads(raw["bounds.json"])
rows = fixture["rows"]
tail = fixture["tail_inclusive"]
delta = lambda row, y: abs(y-row[2])-abs(y-row[1])
assert all(row[1] <= 150 and row[2] <= 150 for row in rows)
mature = [row for row in rows if row[3] is not None and row[3]>=tail]
assert Fraction(sum(delta(r,r[3]) for r in mature),len(mature)) == -20
target = [
    (3,6,Fraction(-50),Fraction(70,3),Fraction(-305,7),Fraction(25)),
    (3,5,Fraction(-45),Fraction(15),Fraction(-155,7),Fraction(25)),
    (4,5,Fraction(-45),Fraction(-11),Fraction(-155,7),Fraction(15,7)),
    (5,5,Fraction(-45),Fraction(-29),Fraction(-155,7),Fraction(-75,7)),
    (4,5,Fraction(-45),Fraction(-11),Fraction(-155,7),Fraction(15,7))]
worlds = 0
for (scenario, supports), check in zip(sorted(fixture["unknown_supports"].items()),target,strict=True):
    domains = iter(range(lo,(150 if hi is None else hi)+1,fixture["step"]) for lo,hi in supports)
    stats = []
    for amounts in product(*([r[3]] if r[3] is not None else next(domains) for r in rows)):
        paired = [(y,delta(r,y)) for r,y in zip(rows,amounts,strict=True)]
        costs = [v for y,v in paired if y>=tail]
        stats.append((len(costs),Fraction(sum(costs),len(costs)),Fraction(sum(v for _,v in paired),len(rows))))
    world_count, tail_score, all_score = zip(*stats)
    endpoints = (min(world_count),max(world_count),min(tail_score),max(tail_score),min(all_score),max(all_score))
    assert endpoints == check
    worlds += len(stats)
    nlo,nhi,tlo,thi,alo,ahi = endpoints
    print(f"{scenario}: tail n={nlo}..{nhi}, tail difference={tlo}..{thi}, all={alo}..{ahi}")
assert worlds == 44921
print(f"{worlds} scenario/completion pairs; fictional million units, not a confidence interval.")
# %%
clocks = {r["id"]:r for r in table("clocks.csv")}
def instant(key):
    r = clocks[key]
    zone = timezone(timedelta(hours={"CST":-6,"CDT":-5}[r["zone"]]))
    return datetime.fromisoformat(r["local"]).replace(tzinfo=zone).astimezone(timezone.utc)
def lead(a,b):
    return int((instant(b)-instant(a)).total_seconds()/60)
assert clocks["J30"]["role"] == "other_cell_warning_issue"
v = [lead("M24","M_start"),lead("J31","J_start"),lead("M24","M_city"),
     lead("J31","J_city"),lead("J30","J_city")]
assert v == [16,17,36,19,27]
print(f"Matched issue to retrospective touchdown: {v[:2]} min; authored city references: {v[2:4]} min.")
print(f"Wrong-cell Joplin warning would give {v[4]} min, not {v[3]}; receipt not verified.")
# %%
forms = table("forms.csv")
by_action = defaultdict(set)
for r in forms:
    by_action[(r["declaration"],r["mission"],r["amendment"])].add((
        r["request"],r["approval_date"],r["obligation_date"],Decimal(r["action_usd"])))
assert len(forms)==9 and len(by_action)==3 and all(len(s)==1 for s in by_action.values())
dedup = sum(next(iter(s))[-1] for s in by_action.values())
naive = sum(Decimal(r["action_usd"]) for r in forms)
assert dedup == Decimal("18294000") and naive == Decimal("54882000")
assert dedup < 50_000_000 <= naive
claims = {r["claim"]:r for r in table("claims.csv")}
candidates = table("candidates.csv")
assert Counter(r["status"] for r in candidates)=={"purpose_only":3,"no_scoped_candidate":1}
for row in candidates:
    claim = claims[row["function"]]
    assert not claim["exact_transaction_key"] and not claim["evidence_key"]
    if row["candidate_form"]:
        assert claims[row["candidate_form"]]["exact_transaction_key"]
dispatch = [claims[k] for k in ("dispatch_count","fema_truckload_testimony")]
assert dispatch[0]["quantity"] == dispatch[1]["quantity"] == "143"
assert dispatch[0]["scope"] != dispatch[1]["scope"] and all(not r["exact_transaction_key"] for r in dispatch)
receipt = {r["key"]:r for r in table("receipt.csv")}
assert receipt["domestic_forward"]["value"]=="220000"
assert not receipt["domestic_recall"]["value"] and not receipt["destination_receipt"]["value"]
assert receipt["destination_receipt"]["precision"]=="not_confirmed"
print(f"Nine printed copies: ${naive:,.0f} naive vs ${dedup:,.0f} for three unique actions.")
print("Three purpose-only matches, zero keyed narrative joins. Similar dispatch counts do not establish receipt.")
print("The reproduced forms do not establish the declaration's final signed net amount.")
# %%
records = table("probe.csv")
sums = defaultdict(Counter)
seen = set()
for r in records:
    key = (r["world"],r["design"],r["x"])
    assert key not in seen
    seen.add(key)
    y = Fraction(r["true_quarters"])/4
    s = sums[(r["design"],"omitted" if r["world"]=="slow_after_6" else "in_family")]
    s["n"] += 1
    if not r["models"]:
        assert not any(r[f] for f in ("low_quarters","high_quarters","middle_quarters"))
        s["abstention"] += 1
        continue
    lo,hi,mid = (Fraction(r[f"{f}_quarters"])/4 for f in ("low","high","middle"))
    assert mid==(lo+hi)/2
    s["covered"] += lo<=y<=hi
    s["ambiguous"] += lo<18<=hi
assert len(seen)==135 and len(sums)==6
for design,n in [("base",24),("low",24),("high",0)]:
    t = sums[(design,"in_family")]
    assert (t["n"],t["covered"],t["ambiguous"],t["abstention"]) == (36,36,n,0)
    print(f"{design}: in-family ambiguous {n}/36")
assert sums[("base","omitted")]["covered"]==2
assert sums[("high","omitted")]["abstention"]==9
print("Omitted law: 2/9 covered before probing, 9/9 abstained after high probe. No field validation.")
# %%
plans = json.loads(raw["plans.json"])
receipt_run = json.loads(raw["restart.json"])
assert hashlib.sha256(raw["plans.json"].encode()).hexdigest() == receipt_run["fixture_sha256"]
ledger_count = rows_checked = 0
statuses = set()
for arms in plans.values():
    assert set(arms) == {"human_only","ai_only","hybrid"}
    for ledger in arms.values():
        assert [r["packet"] for r in ledger] == ["RED","BLUE","GREEN"]
        stock = 8
        for r in ledger:
            assert r["before"]==stock
            status = r["status"]
            statuses.add(status)
            if status=="dispatched":
                assert 0 <= sum(r["requested"]) <= stock
                stock -= sum(r["requested"])
            assert stock == r["after"]
            rows_checked += 1
        ledger_count += 1
assert rows_checked == 27 and sorted(statuses) == receipt_run["dispositions"]
assert ledger_count*4 == receipt_run["resumed_split_checks"] == 36
assert rows_checked*3 == receipt_run["process_exit_checks"] == 81
assert rows_checked == receipt_run["committed_retries_without_duplication"]
print("Checked 27 fictional stock transitions; archived test matrix counts are 36 restarts and 81 process exits.")
print("This cell checks balances and archived matrix size; it does not rerun the crash harness or involve participants.")
