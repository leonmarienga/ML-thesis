"""Independent invariants for the candidate, checking policy across time boundaries."""
from itertools import product
from gateway import FixtureGateway, REVIEW_MS, DEADLINE_MS

good = {"shipments": [[1, 2]]}
bad = {"shipments": [[4, 4]]}
ticks = [0, REVIEW_MS-1, REVIEW_MS, REVIEW_MS+1, DEADLINE_MS-1, DEADLINE_MS, DEADLINE_MS+1]
checks = 0
for key, draft, t, action in product(["fixture-H", "fixture-X"], [False, True], ticks, ["review","final"]):
    app = FixtureGateway()
    if draft:
        assert app.request(key, 0, "initial", good) == {"status":"initial_recorded"}
    can_review = draft and REVIEW_MS <= t < DEADLINE_MS
    r = app.request(key, t, action, good if action=="final" else None)
    expected = ("timed_out" if t>=DEADLINE_MS else "review_locked" if not can_review else
                "review" if action=="review" else "final_recorded")
    assert r["status"] == expected
    advice_expected = expected=="review" and key=="fixture-X"
    assert ("recommendation" in r) is advice_expected
    out = app.outcome(key)
    if expected=="final_recorded":
        assert out["primary"] == [1,3] and out["feasible"]
        assert app.request(key, t, "final", bad) == {"status":"already_closed"}
        assert app.outcome(key)==out
    elif expected=="timed_out":
        assert out["primary"] is None and out["feasible"] is None
    else:
        assert out is None
    checks += 1

for key in ("fixture-H", "fixture-X"):
    app = FixtureGateway()
    assert app.request(key, 0, "initial", good)["status"]=="initial_recorded"
    assert app.request(key, 0, "initial", bad)["status"]=="initial_locked"
    assert app.request(key, REVIEW_MS, "review", {"arm":"hybrid"})["status"]=="invalid_fields"
    assert app.request(key, REVIEW_MS, "review", {"name":"fiction"})["status"]=="invalid_fields"
    assert app.request(key, REVIEW_MS, "review")["status"]=="review"
    assert app.request(key, REVIEW_MS-1, "review")["status"]=="invalid_clock"
    assert app.request(key, REVIEW_MS, "final", bad)["status"]=="final_recorded"
    out = app.outcome(key)
    assert not out["feasible"] and out["primary"]==[0,1]
    out["primary"][0] = 9
    assert app.outcome(key)["primary"]==[0,1]
    assert app.request("other", 0, "review")["status"]=="unknown_fixture"
    fresh = FixtureGateway()
    assert fresh.request(key, DEADLINE_MS-1, "close")["status"]=="not_due"
    assert fresh.request(key, DEADLINE_MS, "close")["status"]=="timed_out"
    assert fresh.outcome(key)["primary"] is None

print(f"{checks} arm, draft, clock and endpoint combinations; both arms also passed mutation and state checks")
