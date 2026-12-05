"""In-memory, fictional-only study boundary candidate; not a web service."""
from copy import deepcopy
from dataclasses import dataclass, field
from score_dispatch import Case, score

CASE = Case.from_dict({
    "need": [[3, 3]], "stock": [4], "route": [3, 3], "handling": 4,
    "cargo": [1], "volume": [1], "weight": [1], "arrival_bp": [[10000, 5000]],
})
REVIEW_MS = 30000
DEADLINE_MS = 60000

@dataclass
class Session:
    arm: str
    release_at: int = REVIEW_MS
    due_at: int = DEADLINE_MS
    draft: dict | None = None
    final: dict | None = None
    now: int = 0

@dataclass
class FixtureGateway:
    sessions: dict = field(default_factory=lambda: {
        "fixture-H": Session("human"),
        "fixture-X": Session("hybrid"),
    })
    _advice: tuple = ((1, 3),)

    def request(self, key, elapsed, action, payload=None):
        # key and elapsed must come from a trusted server context in any later app.
        if key not in self.sessions:
            return {"status": "unknown_fixture"}
        s = self.sessions[key]
        if type(elapsed) is not int or elapsed < s.now:
            return {"status": "invalid_clock"}
        if action not in {"initial", "review", "final", "close"}:
            return {"status": "invalid_action"}
        if action in {"initial", "final"}:
            if type(payload) is not dict or set(payload) != {"shipments"}:
                return {"status": "invalid_fields"}
        elif payload is not None:
            return {"status": "invalid_fields"}
        s.now = elapsed
        if s.final is not None:
            return {"status": "already_closed"}
        if elapsed >= s.due_at:
            s.final = score(CASE, {"state": "timed_out"})
            return {"status": "timed_out"}
        if action == "initial":
            if elapsed >= s.release_at or s.draft is not None:
                return {"status": "initial_locked"}
            s.draft = score(CASE, {"state": "submitted", "shipments": deepcopy(payload["shipments"])})
            return {"status": "initial_recorded"}
        if action == "close":
            return {"status": "not_due"}
        if s.draft is None or elapsed < s.release_at:
            return {"status": "review_locked"}
        if action == "review":
            return {"status": "review", **({"recommendation": [list(x) for x in self._advice]}
                                           if s.arm == "hybrid" else {})}
        s.final = score(CASE, {"state": "submitted", "shipments": deepcopy(payload["shipments"])})
        return {"status": "final_recorded"}

    def outcome(self, key):
        # Internal synthetic test adapter, not a participant-facing action.
        return deepcopy(self.sessions[key].final)
