"""Process-boundary, deterministic assertions for the fictional store."""
from collections import Counter
from contextlib import closing
import json
import multiprocessing as mp
import os
from pathlib import Path
import sqlite3
import tempfile

from gateway import FixtureGateway
from storage import FixtureStore

P = {"shipments": [[2, 2]]}
Q = {"shipments": [[1, 3]]}
H, X = "fixture-H", "fixture-X"

def rows(path):
    # Independent readback via a fresh connection, bypassing the adapter.
    with closing(sqlite3.connect(path)) as db:
        s = {
            k: (arm, elapsed, json.loads(draft), json.loads(final))
            for k, arm, elapsed, draft, final in db.execute(
                "SELECT fixture,arm,elapsed,draft,final FROM state"
            )
        }
        r = list(db.execute("SELECT fixture,request_id,status FROM receipt ORDER BY 1,2"))
        assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    return s, r

def initial(db):
    assert db.request(H, "draft", 2, "initial", P) == {"status": "initial_recorded"}
    assert db.request(X, "draft", 2, "initial", Q) == {"status": "initial_recorded"}

def worker(path, ticket, plan, latch, pipe):
    try:
        latch.wait(timeout=15)
        pipe.send((os.getpid(), ticket, plan, FixtureStore(path).request(H, ticket, 31_000, "final", plan)))
    finally:
        pipe.close()

def parallel(path, requests):
    # Intentional fork on the tested Linux host; no connection inherited.
    ctx = mp.get_context("fork")
    gate = ctx.Barrier(len(requests) + 1)
    jobs = []
    for ticket, plan in requests:
        reader, writer = ctx.Pipe(duplex=False)
        p = ctx.Process(target=worker, args=(path, ticket, plan, gate, writer))
        p.start()
        writer.close()
        jobs.append((p, reader))
    results = []
    try:
        gate.wait(timeout=15)
        for p, reader in jobs:
            assert reader.poll(20), f"worker {p.pid} did not finish"
            results.append(reader.recv())
            p.join(5)
            assert p.exitcode == 0
    finally:
        for p, reader in jobs:
            reader.close()
            if p.is_alive():
                p.terminate()
                p.join(5)
            p.close()
    assert len({r[0] for r in results}) == len(requests)
    return results

def crash(path, when):
    def before():
        os._exit(31)
    db = FixtureStore(path)
    if when == "before":
        db._transition(H, "final", 32_000, "final", P, before)
        os._exit(39)
    db.request(H, "final", 32_000, "final", P)
    os._exit(32)

def assert_crash(path, when, code):
    p = mp.get_context("fork").Process(target=crash, args=(path, when))
    p.start()
    p.join(15)
    if p.is_alive():
        p.terminate()
        p.join(5)
    assert p.exitcode == code
    p.close()

def build(root, name):
    path = root / f"{name}.db"
    d = FixtureStore(path)
    d.seed()
    initial(d)
    return d, path

def oracle(arm, plan):
    g = FixtureGateway()
    assert g.request(arm, 2, "initial", P)["status"] == "initial_recorded"
    assert g.request(arm, 31_000, "final", plan)["status"] == "final_recorded"
    return g.outcome(arm)

def run(root):
    summary = {}
    for name, reqs in {
        "distinct_final_ids": [(f"r{i}", P if i % 2 else Q) for i in range(8)],
        "exact_retries": [("r", P)] * 8,
        "same_id_conflicts": [("r", P)] * 4 + [("r", Q)] * 4,
    }.items():
        db, path = build(root, name)
        prior, _ = rows(path)
        results = parallel(path, reqs)
        states, receipts = rows(path)
        counts = Counter(r[3]["status"] for r in results)
        expected = {
            "distinct_final_ids": {"final_recorded": 1, "already_closed": 7},
            "exact_retries": {"final_recorded": 8},
            "same_id_conflicts": {"final_recorded": 4, "request_conflict": 4},
        }[name]
        assert counts == expected
        winner = next(row for row in results if row[3]["status"] == "final_recorded")
        assert states[X] == prior[X] and states[H][0:2] == ("human", 31_000)
        assert states[H][3] == oracle(H, winner[2])
        assert [pair for pair in receipts if pair[2] == "final_recorded"] == [
            (H, winner[1], "final_recorded")
        ]
        assert db.request(H, winner[1], 61_000, "final", winner[2]) == {"status": "final_recorded"}
        db.seed()  # Restart/init does not erase past receipts or advance time.
        assert rows(path) == (states, receipts)
        summary[name] = {"workers": 8, "statuses": dict(counts), "durable_final_receipts": 1}

    db, path = build(root, "crash")
    before = rows(path)
    assert_crash(path, "before", 31)
    assert rows(path) == before
    assert_crash(path, "after", 32)
    actual, rr = rows(path)
    assert actual[H][3] == oracle(H, P) and actual[X] == before[0][X]
    assert (H, "final", "final_recorded") in rr
    assert db.request(H, "final", 61_000, "final", P) == {"status": "final_recorded"}
    assert rows(path) == (actual, rr)
    summary["interrupted_worker"] = {"precommit_rolls_back": True, "postcommit_retry_recovers": True}

    db, path = build(root, "semantic")
    g = FixtureGateway()
    g.request(H, 2, "initial", P)
    g.request(X, 2, "initial", Q)
    steps = [
        (H, None, 29_999, "review", None),
        (X, None, 29_999, "review", None),
        (H, None, 30_000, "review", None),
        (X, None, 30_000, "review", None),
        (X, None, 29_999, "review", None),
        (H, "final", 31_000, "final", {"shipments": [[4, 4]]}),
        (X, None, 60_000, "review", None),
        (X, None, 60_001, "review", None),
    ]
    for key, req, clock, act, plan in steps:
        out = db.request(key, req, clock, act, plan)
        assert out == g.request(key, clock, act, plan)
        assert ("recommendation" in out) == (key == X and clock == 30_000)
    s, r = rows(path)
    assert s[H][3] == g.outcome(H) and s[H][3]["primary"] == [0, 1] and s[H][3]["feasible"] is False
    assert s[X][3] == g.outcome(X) and s[X][3]["primary"] is None and s[X][3]["status"] == "timed_out"
    assert {x[:2] for x in r} == {(H, "draft"), (X, "draft"), (H, "final")}
    assert db.request(X, "draft", 61_000, "initial", Q)["status"] == "initial_recorded"
    assert db.request(H, "draft", 61_000, "initial", Q)["status"] == "request_conflict"
    invalid = [
        ("fictional-unknown", "id", 1, "final", P, "unknown_fixture"),
        (H, "id", True, "final", P, "invalid_clock"),
        (H, "id", "30000", "final", P, "invalid_clock"),
        (H, "id", 2**31, "final", P, "invalid_clock"),
        (H, "id", 1, "close", None, "invalid_action"),
        (H, " ", 1, "final", P, "invalid_request_id"),
        (H, "id", 1, "final", {"shipments": [[float("nan")]]}, "invalid_fields"),
        (H, "id", 1, "review", None, "invalid_fields"),
    ]
    for *args, reason in invalid:
        assert db.request(*args) == {"status": reason}
    assert rows(path) == (s, r)
    summary["semantics"] = {"gateway_comparisons": len(steps), "invalid_cases": len(invalid),
                            "infeasible_primary": [0, 1], "timed_out_primary": None,
                            "no_stored_review_response": True}
    return summary

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        print(json.dumps(run(Path(d)), sort_keys=True, indent=2))
