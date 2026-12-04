"""Offline RQ5 integration fixture. No ingestion, participant records or services."""
from dataclasses import replace
from hashlib import sha256
import json

from score_dispatch import Case, score

ARMS = ("unaided", "independent_ai", "hybrid")
DEFINITIONS = (
    ("RED", dict(need=[[4, 4]], stock=[6], route=[4, 4], handling=6,
                 cargo=[1], volume=[1], weight=[1], arrival_bp=[[10000, 5000]])),
    ("BLUE", dict(need=[[4, 4]], stock=[6], route=[4, 0], handling=6,
                  cargo=[1], volume=[1], weight=[1], arrival_bp=[[10000, 10000]])),
    ("GREEN", dict(need=[[2, 2]], stock=[6], route=[2, 2], handling=6,
                   cargo=[1], volume=[1], weight=[1], arrival_bp=[[10000, 10000]])),
)
FIXTURE = {
    "unaided": (("draft", "review", "final", (1, 2)),
                ("draft", "review", "final", (1, 0)),
                ("draft", "review", "final", (3, 0))),
    "independent_ai": (("model", "final", (2, 3)),
                       ("model", "final", (0, 0)),
                       ("model", "final", (0, 1))),
    "hybrid": (("draft", "advice", "final", (2, 2)),
               ("draft", "advice", "final", (0, 1)),
               ("draft", "advice", "missing", None)),
}

def serialize(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()

def process(regime, sequence):
    if regime not in ARMS or len(sequence) != len(DEFINITIONS):
        raise ValueError("wrong fictional regime or packet count")
    stock = (6,)
    rows = []
    for (packet, definition), event in zip(DEFINITIONS, sequence, strict=True):
        prefix = {"unaided": ("draft", "review"), "hybrid": ("draft", "advice"),
                  "independent_ai": ("model",)}[regime]
        if type(event) is not tuple or len(event) != len(prefix) + 2 or event[:len(prefix)] != prefix:
            raise ValueError("wrong fictional event ordering for " + regime)
        terminal, plan = event[-2:]
        if terminal == "final" and plan is not None:
            envelope = dict(state="submitted", shipments=[list(plan)])
        elif terminal == "missing" and plan is None:
            envelope = dict(state="missing")
        else:
            raise ValueError("wrong fictional terminal state")
        case = replace(Case.from_dict(definition), stock=stock)
        result = score(case, envelope)
        # Explicit fixture rule: act only on the final accepted dispatch.
        # Accepted departure depletes stock, including stock lost in transit.
        after = tuple(start - sum(row) for start, row in zip(stock, envelope["shipments"], strict=True)) \
            if result["feasible"] is True else stock
        rows.append(dict(packet=packet, common_case_sha256=sha256(serialize(definition)).hexdigest(),
                         steps=list(event[:-1]), stock_before=list(stock), stock_after=list(after),
                         shipment=envelope.get("shipments"), **result))
        stock = after
    return rows

def replay(fixture=FIXTURE):
    if set(fixture) != set(ARMS):
        raise ValueError("missing or unexpected fictional regime")
    return dict(mode="fictional-only", shared_cases=[key for key, _ in DEFINITIONS],
                regimes={arm: process(arm, fixture[arm]) for arm in ARMS})

if __name__ == "__main__":
    print(json.dumps(replay(), sort_keys=True, indent=2))
