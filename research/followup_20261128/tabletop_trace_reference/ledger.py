"""Synthetic reference trace checker; not a participant data collector."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Scenario:
    need: tuple
    cap: tuple
    stock: int
    recommendation: tuple
    version: str


@dataclass(frozen=True)
class Event:
    id: str
    action: str
    plan: tuple | None = None
    version: str | None = None


def plan_shape(q, size):
    return isinstance(q, tuple) and len(q) == size and all(type(x) is int for x in q)


def score(s, q):
    if not plan_shape(q, len(s.need)) or any(x < 0 for x in q):
        return Fraction(0), "invalid_quantity"
    if sum(q) > s.stock:
        return Fraction(0), "stock"
    if any(x > y for x,y in zip(q,s.cap)):
        return Fraction(0), "route"
    return min(Fraction(min(x,n),n) for x,n in zip(q,s.need) if n > 0), None


class Ledger:
    """Trial-local logical ordering; persistence, assignment and clock are out of scope."""
    def __init__(self,s,arm):
        if arm not in ("unaided","assisted") or not any(n > 0 for n in s.need):
            raise ValueError("invalid trial")
        self.s = s
        self.arm = arm
        self.initial = self.final = self.result = self.response = None
        self.revealed = False
        self.terminal = False
        self.records = {}

    def record(self,e):
        if e.id in self.records:
            if self.records[e.id] != e:
                raise ValueError("conflicting retry")
            return "retry"
        if self.terminal:
            raise ValueError("trial is closed")
        action = e.action
        new_result = None
        if action == "initial":
            if self.arm != "assisted" or self.initial is not None or not plan_shape(e.plan,len(self.s.need)) or e.version is not None:
                raise ValueError("initial not allowed")
            self.initial = e.plan
        elif action == "reveal":
            if (self.arm != "assisted" or self.initial is None or self.revealed or
                e.version != self.s.version or e.plan != self.s.recommendation):
                raise ValueError("reveal not allowed")
            self.revealed = True
        elif action in ("timeout","withdrawal"):
            if e.plan is not None or e.version is not None:
                raise ValueError("no outcome for incomplete trial")
            self.terminal = True
            self.response = action
        elif action in ("submit","accept","edit","reject"):
            if e.version is not None or not plan_shape(e.plan,len(self.s.need)):
                raise ValueError("malformed submission")
            if self.arm == "unaided":
                if action != "submit":
                    raise ValueError("unaided cannot respond to advice")
            else:
                if not self.revealed or action == "submit":
                    raise ValueError("requires committed initial and revealed advice")
                if action == "accept" and e.plan != self.s.recommendation:
                    raise ValueError("accept must equal recommendation")
                if action == "reject" and e.plan != self.initial:
                    raise ValueError("reject must preserve initial choice")
                if action == "edit" and e.plan in (self.initial,self.s.recommendation):
                    raise ValueError("edited plan is not distinct")
            new_result = score(self.s,e.plan)
            self.final = e.plan
            self.terminal = True
            self.response = action
        else:
            raise ValueError("unknown event")
        if new_result is not None:
            self.result = new_result
        self.records[e.id] = e
        return "recorded"
