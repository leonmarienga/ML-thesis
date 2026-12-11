import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
START = 8

def connect(path):
    c = sqlite3.connect(path, isolation_level=None)
    c.execute("PRAGMA journal_mode=DELETE")
    c.execute("PRAGMA synchronous=FULL")
    c.execute("CREATE TABLE IF NOT EXISTS session (id INTEGER PRIMARY KEY CHECK(id=1), slot INTEGER NOT NULL, stock INTEGER NOT NULL)")
    c.execute("CREATE TABLE IF NOT EXISTS ledger (slot INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
    c.execute("INSERT OR IGNORE INTO session VALUES (1, 0, ?)", (START,))
    return c

def apply(path, slot, row, stop=""):
    c = connect(path)
    wire = json.dumps(row, sort_keys=True, separators=(",", ":"))
    try:
        c.execute("BEGIN IMMEDIATE")
        old = c.execute("SELECT payload FROM ledger WHERE slot=?", (slot,)).fetchone()
        if old:
            c.execute("ROLLBACK")
            return "retry" if old[0] == wire else "conflict"
        cursor, before = c.execute("SELECT slot, stock FROM session").fetchone()
        if slot != cursor or row["before"] != before:
            c.execute("ROLLBACK")
            return "out_of_order"
        after = before - sum(row["requested"]) if row["status"] == "dispatched" else before
        if after != row["after"] or after < 0:
            raise ValueError("inconsistent fixture")
        c.execute("UPDATE session SET slot=?, stock=? WHERE id=1", (slot + 1, after))
        if stop == "before_ledger":
            os._exit(71)
        c.execute("INSERT INTO ledger VALUES (?,?)", (slot, wire))
        if stop == "before_commit":
            os._exit(72)
        c.execute("COMMIT")
        if stop == "after_commit":
            os._exit(73)
        return "applied"
    finally:
        c.close()

def child(path, slot, row, stop=""):
    call = subprocess.run([sys.executable, "-I", str(Path(__file__).resolve()), "apply", str(path),
                           str(slot), json.dumps(row), stop], capture_output=True, text=True)
    assert not call.stderr, call.stderr
    return call.returncode, call.stdout.strip()

def snapshot(path):
    c = sqlite3.connect(path)
    try:
        return (c.execute("SELECT slot, stock FROM session").fetchone(),
                [json.loads(r[0]) for r in c.execute("SELECT payload FROM ledger ORDER BY slot")])
    finally:
        c.close()

def verify():
    fixture = json.loads((ROOT / "PLANS.json").read_text())
    assert len(fixture) == 3
    split_checks = volatile_errors = crash_checks = retries = 0
    statuses = set()
    with tempfile.TemporaryDirectory(prefix="fictional-rq5-") as tmp:
        for i, arms in enumerate(fixture.values()):
            assert set(arms) == {"ai_only", "human_only", "hybrid"}
            for j, rows in enumerate(arms.values()):
                assert len(rows) == 3
                statuses.update(row["status"] for row in rows)
                for split in range(4):
                    path = Path(tmp) / f"split{i}-{j}-{split}.db"
                    connect(path).close()
                    for k in range(split):
                        assert apply(path, k, rows[k]) == "applied"
                    cursor, ledger = snapshot(path)
                    assert len(ledger) == split and cursor[0] == split
                    # Volatile comparator only evaluated for genuine outstanding work.
                    if split in (1, 2):
                        volatile_errors += cursor != (0, START)
                    for k in range(cursor[0], len(rows)):
                        assert child(path, k, rows[k]) == (0, "applied")
                    assert snapshot(path) == ((3, rows[-1]["after"]), rows)
                    split_checks += 1
                for k, row in enumerate(rows):
                    for phase, exit_code in (("before_ledger",71), ("before_commit",72), ("after_commit",73)):
                        path = Path(tmp) / f"fault{i}-{j}-{k}-{phase}.db"
                        connect(path).close()
                        for l in range(k):
                            assert apply(path, l, rows[l]) == "applied"
                        if k + 1 < len(rows):
                            assert child(path, k + 1, rows[k + 1]) == (0, "out_of_order")
                        assert child(path, k, row, phase) == (exit_code, "")
                        committed = phase == "after_commit"
                        assert snapshot(path) == ((k + int(committed), row["after"] if committed else row["before"]), rows[:k + int(committed)])
                        assert child(path, k, row) == (0, "retry" if committed else "applied")
                        assert child(path, k, dict(row, packet="conflicting-fixture")) == (0, "conflict")
                        assert snapshot(path) == ((k + 1, row["after"]), rows[:k+1])
                        crash_checks += 1
                        retries += committed
    assert (split_checks, volatile_errors, crash_checks, retries) == (36, 18, 81, 27)
    assert "dispatched" in statuses and len(statuses) == 3
    print(json.dumps(dict(fixture_sha256=hashlib.sha256((ROOT/"PLANS.json").read_bytes()).hexdigest(),
                          resumed_split_checks=split_checks, volatile_outstanding_resets=volatile_errors,
                          process_exit_checks=crash_checks, committed_retries_without_duplication=retries,
                          dispositions=sorted(statuses)), sort_keys=True))

if __name__ == "__main__":
    if len(sys.argv) == 6 and sys.argv[1] == "apply":
        _, _, path, slot, row, stop = sys.argv
        print(apply(path, int(slot), json.loads(row), stop))
    else:
        verify()
