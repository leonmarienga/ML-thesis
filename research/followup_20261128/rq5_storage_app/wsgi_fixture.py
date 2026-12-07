"""Fictional-only in-process integration of the request and storage contracts."""
import json
import sqlite3

from app import CAP, TabletopApp, distinct, invalid_constant
from storage import ARMS, WRITE, FixtureStore

PATH = "/fictional/v1/dispatch"
CACHE = "no-store, private"

class DurableFixtureApp:
    def __init__(self, path, trusted_clock):
        self._store = FixtureStore(path)
        self._trusted_clock = trusted_clock

    def __call__(self, env, start):
        reply = lambda status, tag: TabletopApp.reply(start, status, {"status": tag})
        if env.get("PATH_INFO") != PATH or env.get("QUERY_STRING"):
            return reply("404 Not Found", "not_found")
        if env.get("REQUEST_METHOD") != "POST":
            return reply("405 Method Not Allowed", "method_not_allowed")
        key = env.get("thesis.fictional_fixture")
        if not isinstance(key, str) or key not in ARMS:
            return reply("403 Forbidden", "fixture_required")
        if env.get("CONTENT_TYPE") != "application/json":
            return reply("415 Unsupported Media Type", "unsupported_media")
        size = env.get("CONTENT_LENGTH", "")
        if not isinstance(size, str) or not size.isascii() or not size.isdigit() or len(size) > 4:
            return reply("400 Bad Request", "invalid_length")
        if not 1 <= int(size) <= CAP:
            return reply("413 Payload Too Large", "invalid_length")
        raw = env["wsgi.input"].read(int(size))
        if len(raw) != int(size):
            return reply("400 Bad Request", "invalid_body")
        try:
            doc = json.loads(raw.decode("utf-8"), object_pairs_hook=distinct, parse_constant=invalid_constant)
            if type(doc) is not dict or type(doc.get("action")) is not str:
                raise ValueError("wrong envelope")
            action = doc["action"]
            if action not in WRITE | {"review"}:
                raise ValueError("wrong action")
            expected = {"action", "request_id", "shipments"} if action in WRITE else {"action"}
            if set(doc) != expected:
                raise ValueError("wrong fields")
        except (UnicodeError, ValueError, RecursionError):
            return reply("400 Bad Request", "invalid_body")
        try:
            clock = self._trusted_clock(key)
        except (LookupError, RuntimeError):
            return reply("503 Service Unavailable", "fixture_unavailable")
        try:
            result = self._store.request(
                key, doc.get("request_id"), clock, action,
                {"shipments": doc["shipments"]} if action in WRITE else None,
            )
        except sqlite3.Error:
            # Use the same opaque retry response for temporary store failures.
            return reply("503 Service Unavailable", "fixture_unavailable")
        tag = result["status"]
        if tag == "request_conflict":
            return reply("409 Conflict", tag)
        if tag == "invalid_clock":
            return reply("503 Service Unavailable", "fixture_unavailable")
        if tag in {"invalid_request_id", "invalid_fields"}:
            return reply("400 Bad Request", tag)
        if tag == "review" and "recommendation" in result:
            # Defense in depth; an unexpected store output never publishes for unaided fixtures.
            if ARMS[key] != "hybrid" or action != "review":
                return reply("503 Service Unavailable", "fixture_unavailable")
            return TabletopApp.reply(start, "200 OK", {
                "status": tag, "recommendation": result["recommendation"]
            })
        return reply("200 OK", tag)
