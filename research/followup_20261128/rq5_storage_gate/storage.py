"""Transactional fixture-only state and receipt adapter. No network or participants."""
from contextlib import closing
import hashlib
import json
import re
import sqlite3

from gateway import FixtureGateway, Session

ARMS = {"fixture-H": "human", "fixture-X": "hybrid"}
WRITE = {"initial", "final"}
KEPT = {"initial_recorded", "final_recorded", "timed_out"}
SCHEMA = """
CREATE TABLE IF NOT EXISTS state (
  fixture TEXT PRIMARY KEY,
  arm TEXT NOT NULL CHECK(arm IN ("human", "hybrid")),
  elapsed INTEGER NOT NULL CHECK(elapsed BETWEEN 0 AND 2147483647),
  draft TEXT NOT NULL,
  final TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS receipt (
  fixture TEXT NOT NULL REFERENCES state(fixture),
  request_id TEXT NOT NULL,
  signature TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ("initial_recorded", "final_recorded", "timed_out")),
  PRIMARY KEY(fixture, request_id)
);
"""

def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False)

class FixtureStore:
    def __init__(self, path):
        self.path = path

    def _open(self):
        conn = sqlite3.connect(self.path, isolation_level=None, timeout=12)
        conn.execute("PRAGMA foreign_keys=ON")
        return conn

    def seed(self):
        """Create only the fixed fictional fixtures. Never reset an existing case."""
        with closing(self._open()) as db:
            db.executescript(SCHEMA)
            db.execute("BEGIN IMMEDIATE")
            try:
                for token, arm in ARMS.items():
                    db.execute("INSERT OR IGNORE INTO state VALUES (?,?,0,?,?)", (token, arm, "null", "null"))
                if dict(db.execute("SELECT fixture, arm FROM state")) != ARMS:
                    raise ValueError("fictional roster mismatch")
                db.commit()
            except BaseException:
                db.rollback()
                raise

    def request(self, fixture, request_id, elapsed, action, payload=None):
        return self._transition(fixture, request_id, elapsed, action, payload, None)

    def _transition(self, fixture, request_id, elapsed, action, payload, before_commit):
        # Injection is for the isolated harness crash test, not part of the fixture request API.
        if not isinstance(fixture, str) or fixture not in ARMS:
            return {"status": "unknown_fixture"}
        if type(elapsed) is not int or not 0 <= elapsed <= 2**31 - 1:
            return {"status": "invalid_clock"}
        if type(action) is not str or action not in WRITE | {"review"}:
            return {"status": "invalid_action"}
        if action in WRITE:
            if not isinstance(request_id, str) or not re.fullmatch("[a-zA-Z0-9_-]{1,64}", request_id):
                return {"status": "invalid_request_id"}
            if type(payload) is not dict or set(payload) != {"shipments"}:
                return {"status": "invalid_fields"}
            try:
                encoded = canonical([action, payload]).encode("ascii")
            except (TypeError, ValueError, RecursionError, UnicodeError):
                return {"status": "invalid_fields"}
            if len(encoded) > 4096:
                return {"status": "invalid_fields"}
            signature = hashlib.sha256(encoded).hexdigest()
        elif request_id is not None or payload is not None:
            return {"status": "invalid_fields"}

        with closing(self._open()) as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                arm, now, draft, final = db.execute(
                    "SELECT arm,elapsed,draft,final FROM state WHERE fixture=?", (fixture,)
                ).fetchone()
                if arm != ARMS[fixture]:
                    raise ValueError("fictional arm mismatch")
                if action in WRITE:
                    receipt = db.execute(
                        "SELECT signature,status FROM receipt WHERE fixture=? AND request_id=?",
                        (fixture, request_id),
                    ).fetchone()
                    if receipt is not None:
                        db.commit()
                        return {"status": receipt[1] if receipt[0] == signature else "request_conflict"}
                session = Session(arm=arm, now=now, draft=json.loads(draft), final=json.loads(final))
                engine = FixtureGateway(sessions={fixture: session})
                outcome = engine.request(fixture, elapsed, action, payload)
                db.execute(
                    "UPDATE state SET elapsed=?,draft=?,final=? WHERE fixture=?",
                    (session.now, canonical(session.draft), canonical(session.final), fixture),
                )
                if action in WRITE and outcome["status"] in KEPT:
                    db.execute(
                        "INSERT INTO receipt VALUES(?,?,?,?)",
                        (fixture, request_id, signature, outcome["status"]),
                    )
                if before_commit is not None:
                    before_commit()
                db.commit()
                return outcome
            except BaseException:
                db.rollback()
                raise
