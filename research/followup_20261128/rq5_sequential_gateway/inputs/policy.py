"""Fictional-only allocation policy, with evaluator-only arrival data."""
from fractions import Fraction
from itertools import product
import json
from hashlib import sha1, sha256
from pathlib import Path
import sys
from score_dispatch import Case, score

CARDS = Path(__file__).with_name("cards.json")
POLICIES = {"point": "point", "interval": "lower"}
VISIBLE_KEYS = {"name","need","route","handling","lower","point","upper"}

def case(card, stock, arrivals):
    return Case.from_dict(dict(need=[card["need"]], stock=[stock], route=card["route"],
          handling=card["handling"], cargo=[1], volume=[1], weight=[1], arrival_bp=[arrivals]))

def submitted(q):
    return dict(state="submitted", shipments=[list(q)])

def choose(card, stock, method):
    if set(card) != VISIBLE_KEYS or any(not 0 <= l <= p <= u <= 10000 for l,p,u in
             zip(card["lower"],card["point"],card["upper"],strict=True)):
        raise ValueError("invalid public planning card")
    guard, model = case(card,stock,card["upper"]), case(card,stock,card[POLICIES[method]])
    best = None
    for q in product(*(range(min(cap,stock)+1) for cap in card["route"])):
        if not score(guard, submitted(q))["feasible"]:
            continue
        hit = score(model, submitted(q))
        rank = (Fraction(*hit["primary"]), Fraction(*hit["weighted_delivered"]), -sum(q), tuple(-x for x in q))
        if best is None or rank > best[0]:
            best = rank, q
    return best[1]

def trajectory(cards, methods):
    stock = 8
    trace = []
    for card, method in zip(cards, methods, strict=True):
        q=choose(card,stock,method)
        trace.append((q,stock))
        stock -= sum(q)
    return trace

def main():
    cards_file = Path(__file__).with_name(sys.argv[1]) if len(sys.argv) == 2 else CARDS
    cards = json.loads(cards_file.read_bytes())
    scorer = Path(__file__).with_name("score_dispatch.py").read_bytes()
    if sha1(b"blob "+str(len(scorer)).encode()+b"\0"+scorer).hexdigest() != "473dd01760a5d1dc8f5ea433461aa82081f9a2ea":
        raise ValueError("unexpected scorer source")
    # Policy outputs are frozen before any evaluation path is constructed.
    traces = {m: trajectory(cards,[m]*len(cards)) for m in POLICIES}
    rows=[]
    paths=list(product(("lower","point","upper"), repeat=len(cards)))
    paths.append(("stress","point","point"))
    for path in paths:
        for model, trace in traces.items():
            ledger=[]
            for card, tier, (q,stock) in zip(cards,path,trace,strict=True):
                # A blackout outside the lower envelope, not another sampled event.
                arrivals=[0,10000] if tier=="stress" else card[tier]
                hit=score(case(card,stock,arrivals),submitted(q))
                ledger.append(dict(packet=card["name"],stock_before=stock,stock_after=stock-sum(q),
                            sent=list(q),realized_arrival_bp=arrivals,**hit))
            rows.append(dict(path=list(path),policy=model,ledger=ledger))
    print(json.dumps(dict(scope="fictional-only",cards_sha256=sha256(cards_file.read_bytes()).hexdigest(),
                          receipts=rows),sort_keys=True,separators=(",",":")))
if __name__=="__main__":
    main()
