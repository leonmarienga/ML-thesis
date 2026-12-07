"""In-process WSGI checks with independently read durable fixture state."""
from contextlib import closing
import io
import json
from pathlib import Path
import sqlite3
import tempfile
from wsgiref.util import setup_testing_defaults
from wsgiref.validate import validator

from storage import FixtureStore
from wsgi_fixture import DurableFixtureApp, PATH

H, X = "fixture-H", "fixture-X"
P, Q = [[2, 2]], [[1, 3]]
NOT_SET = object()

def run(root):
    path = root / "replay.sqlite"
    FixtureStore(path).seed()
    samples = []
    elapsed = {H: 5, X: 5}

    def time(key):
        samples.append(key)
        value = elapsed[key]
        if isinstance(value, Exception):
            raise value
        return value

    def open_app(where=path):
        return validator(DurableFixtureApp(where, time))

    app = open_app()
    replies = []

    def call(doc, *, fixture=H, raw=None, route=PATH, query="", method="POST",
             media="application/json", length=NOT_SET, extra_env=None, use=None):
        body = json.dumps(doc, separators=(",", ":")).encode() if raw is None else raw
        err = io.StringIO()
        env = {
            "REQUEST_METHOD": method, "PATH_INFO": route, "SCRIPT_NAME": "", "QUERY_STRING": query,
            "CONTENT_TYPE": media, "CONTENT_LENGTH": str(len(body)) if length is NOT_SET else length,
            "wsgi.input": io.BytesIO(body), "wsgi.errors": err,
        }
        if fixture is not None:
            env["thesis.fictional_fixture"] = fixture
        if extra_env:
            env.update(extra_env)
        setup_testing_defaults(env)
        wire = []

        def start(status, headers, exc_info=None):
            assert exc_info is None
            wire.append((int(status.split()[0]), dict(headers)))
        it = (app if use is None else use)(env, start)
        try:
            data = b"".join(it)
        finally:
            if hasattr(it, "close"):
                it.close()
        assert not err.getvalue()
        assert len(wire) == 1
        code, hdr = wire[0]
        assert hdr == {"Content-Type": "application/json", "Content-Length": str(len(data)),
                       "Cache-Control": "no-store, private"}
        value = json.loads(data)
        assert set(value) <= {"status", "recommendation"} and type(value["status"]) is str
        if "recommendation" in value:
            assert fixture == X and doc == {"action": "review"} and value == {
                "status": "review", "recommendation": Q
            }
        replies.append((code, value["status"]))
        return code, value

    def expect(doc, code, tag, recommendation=False, **kw):
        assert call(doc, **kw) == (code, {"status": tag, **({"recommendation": Q} if recommendation else {})})

    def public(action, request, plan):
        return {"action": action, "request_id": request, "shipments": plan}

    def state():
        with closing(sqlite3.connect(path)) as db:
            s = list(db.execute("SELECT fixture,arm,elapsed,draft,final FROM state ORDER BY fixture"))
            r = list(db.execute("SELECT fixture,request_id,status FROM receipt ORDER BY 1,2"))
            assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            return s, r

    review = {"action": "review"}
    start = state()
    denied = [
        (review, 404, "not_found", {"route": "/fictional/dispatch"}),
        (review, 404, "not_found", {"query": "fixture=fixture-X"}),
        (review, 405, "method_not_allowed", {"method": "GET"}),
        (review, 403, "fixture_required", {"fixture": None, "extra_env": {"HTTP_X_FIXTURE": X}}),
        (review, 403, "fixture_required", {"fixture": "not-a-fixture"}),
        (review, 415, "unsupported_media", {"media": "text/plain"}),
        (review, 400, "invalid_length", {"length": "1.5", "use": DurableFixtureApp(path, time)}),
        (review, 413, "invalid_length", {"length": "4097"}),
        (review, 400, "invalid_body", {"length": "200"}),
        (review, 400, "invalid_body", {"raw": b"\xff"}),
        (review, 400, "invalid_body", {"raw": b"{\"action\":\"review\",\"action\":\"final\"}"}),
        (review, 400, "invalid_body", {"raw": b"{\"action\":\"review\",\"elapsed\":NaN}"}),
        ({"action": "review", "clock": 31000}, 400, "invalid_body", {}),
        ({"action": "review", "fixture": X}, 400, "invalid_body", {}),
        ({"action": "review", "request_id": "foo"}, 400, "invalid_body", {}),
        ({"action": "final", "shipments": P}, 400, "invalid_body", {}),
        ({"action": "close"}, 400, "invalid_body", {}),
        ([], 400, "invalid_body", {}),
    ]
    for doc, code, tag, opts in denied:
        expect(doc, code, tag, **opts)
    assert state() == start and samples == []

    expect(public("initial", "invalid ID", P), 400, "invalid_request_id")
    elapsed[H] = RuntimeError("test-only unavailable clock")
    expect(review, 503, "fixture_unavailable")
    elapsed[H] = True
    expect(review, 503, "fixture_unavailable")
    elapsed[H] = 5
    expect(review, 503, "fixture_unavailable", use=open_app(root / "no_schema.sqlite"))
    assert state() == start
    before_workflow = len(replies)

    expect(public("initial", "init", P), 200, "initial_recorded")
    expect(public("initial", "init", Q), 200, "initial_recorded", fixture=X)
    elapsed.update({H: 29_999, X: 29_999})
    expect(review, 200, "review_locked")
    expect(review, 200, "review_locked", fixture=X)
    elapsed.update({H: 30_000, X: 30_000})
    expect(review, 200, "review")
    expect(review, 200, "review", fixture=X, recommendation=True)
    restarted = open_app()
    expect(review, 200, "review", fixture=H, use=restarted)
    expect(review, 200, "review", fixture=X, use=restarted, recommendation=True)
    elapsed.update({H: 30_001, X: 30_001})
    bad_shipments = [[4, 4]]
    expect(public("final", "submit", bad_shipments), 200, "final_recorded", use=restarted)
    finalized = state()
    expect(public("final", "submit", P), 409, "request_conflict", use=open_app())
    assert state() == finalized
    elapsed.update({H: 60_000, X: 60_000})
    # Human replay survives a fresh app and cutoff without changing its state.
    expect(public("final", "submit", bad_shipments), 200, "final_recorded", use=open_app(),
           raw=b'{ "shipments": [[4,4]], "request_id": "submit", "action": "final" }')
    assert state() == finalized
    expect(public("final", "second", P), 200, "already_closed")
    expect(review, 200, "already_closed")
    expect(review, 200, "timed_out", fixture=X, use=open_app())
    expect(review, 200, "already_closed", fixture=X)
    expect(public("initial", "init", Q), 200, "initial_recorded", fixture=X, use=open_app())
    elapsed[X] = 59_999
    expect(review, 503, "fixture_unavailable", fixture=X)
    states, receipts = state()
    assert receipts == [(H, "init", "initial_recorded"), (H, "submit", "final_recorded"),
                        (X, "init", "initial_recorded")]
    outcomes = {k: json.loads(final) for k, arm, clock, draft, final in states}
    times = {k: clock for k, arm, clock, draft, final in states}
    assert times == {H: 60_000, X: 60_000}
    assert outcomes[H]["primary"] == [0, 1] and outcomes[H]["feasible"] is False
    assert outcomes[X]["primary"] is None and outcomes[X]["status"] == "timed_out"
    assert len(replies) == 39, len(replies)
    return {"replies_checked": len(replies), "preclock_rejections": len(denied),
            "storage_or_clock_and_id_error_checks": before_workflow - len(denied),
            "workflow_responses": len(replies)-before_workflow,
            "durable_final_receipts": 1, "infeasible_primary": outcomes[H]["primary"],
            "timed_out_primary": outcomes[X]["primary"],
            "no_store_on_every_response": True, "tested_no_network_listener": True}

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        print(json.dumps(run(Path(d)), sort_keys=True, indent=2))
