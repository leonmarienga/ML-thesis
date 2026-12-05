"""WSGI application slice, invoked only by a fictional, in-process harness."""
import json
from threading import Lock
from gateway import FixtureGateway

CAP = 4096

def distinct(items):
    d = {}
    for k, v in items:
        if k in d:
            raise ValueError("duplicate field")
        d[k] = v
    return d

def invalid_constant(value):
    raise ValueError("nonfinite constant")

class TabletopApp:
    def __init__(self, trusted_clock, fixture):
        self.clock = trusted_clock
        self.fixture = fixture
        self.guard = Lock()  # process-local; NOT datastore transaction or cross-worker mutex.

    @staticmethod
    def reply(start, status, data):
        body = json.dumps(data, allow_nan=False, separators=(",", ":")).encode()
        start(status, [
            ("Content-Type", "application/json"), ("Content-Length", str(len(body))),
            ("Cache-Control", "no-store, private"),
        ])
        return [body]

    def __call__(self, env, start):
        reply = lambda status, tag: self.reply(start, status, {"status": tag})
        if env.get("PATH_INFO") != "/fictional/dispatch" or env.get("QUERY_STRING"):
            return reply("404 Not Found", "not_found")
        if env.get("REQUEST_METHOD") != "POST":
            return reply("405 Method Not Allowed", "method_not_allowed")
        # Custom WSGI key only; do not read fixture or clock from the payload or HTTP headers.
        key = env.get("thesis.fictional_fixture")
        if not isinstance(key, str) or key not in self.fixture.sessions:
            return reply("403 Forbidden", "fixture_required")
        if env.get("CONTENT_TYPE") != "application/json":
            return reply("415 Unsupported Media Type", "unsupported_media")
        size = env.get("CONTENT_LENGTH", "")
        if not isinstance(size, str) or not size.isascii() or not size.isdigit() or len(size)>4:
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
            if action not in {"initial", "review", "final"}:
                raise ValueError("wrong action")
            expected = {"action", "shipments"} if action in {"initial","final"} else {"action"}
            if set(doc) != expected:
                raise ValueError("wrong fields")
        except (UnicodeError, ValueError, RecursionError):
            return reply("400 Bad Request", "invalid_body")
        payload = {"shipments":doc["shipments"]} if "shipments" in doc else None
        with self.guard:
            result = self.fixture.request(key, self.clock(key), action, payload)
        return self.reply(start, "200 OK", result)
