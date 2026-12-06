"""Fictional causal policy controlled test; uses two source-pinned predecessors."""
import csv, hashlib, importlib.util, itertools, sys
from fractions import Fraction as F
from pathlib import Path

prior = Path(sys.argv[2])
if hashlib.sha256(prior.read_bytes()).hexdigest() != "261e7d3fe6c21955628047c009c96b5518c521102f0c7a933560634f5ac2fdcf":
    raise ValueError("wrong rollout")
spec = importlib.util.spec_from_file_location("fixture", prior)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
P = {"openheavy": (4,1,1), "equal": (2,2,2), "closedheavy": (1,1,4)}
POLICIES = ("myopic","nominal","protected","robust")
w = csv.writer(sys.stdout,lineterminator="\n")
w.writerow(("stock","first","priority","rule","first_a","first_b","remaining","first_min","first_delivered","next_open_min","next_half_min","next_closed_min","utility_openheavy","utility_equal","utility_closedheavy"))
for stock, first, c in itertools.product(range(3,7),m.WORLDS,(F(1,2),F(1),F(2))):
    current = m.case(first,stock)
    baseline = m.select(current)
    transitions = {s: tuple(m.select(m.case(kind,s))[1] for kind in m.WORLDS) for s in range(stock+1)}
    def util(a, r):
        return c*a[1]+sum(x*y for x,y in zip(P[r],transitions[a[3]]))/6
    def tie(a):
        return (a[1],a[2],-sum(a[0]),tuple(-v for v in a[0]))
    possible = list(m.feasible(current))
    for rule in POLICIES:
        a = {
            "myopic": lambda: baseline,
            "nominal": lambda: max(possible,key=lambda a:(util(a,"openheavy"),*tie(a))),
            "protected": lambda: max((a for a in possible if a[1]>=baseline[1]), key=lambda a:(util(a,"openheavy"),*tie(a))),
            "robust": lambda: max(possible,key=lambda a:(min(util(a,r) for r in P),*tie(a))),
        }[rule]()
        w.writerow((stock,first,c,rule,*a[0],a[3],a[1],a[2],*transitions[a[3]],*(util(a,r) for r in P)))
