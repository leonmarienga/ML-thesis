"""Exact conditional volume guards on the pinned two-packet simulator."""
import csv, hashlib, importlib.util, itertools, sys
from fractions import Fraction as F
from pathlib import Path

p=Path(sys.argv[2])
if hashlib.sha256(p.read_bytes()).hexdigest()!="261e7d3fe6c21955628047c009c96b5518c521102f0c7a933560634f5ac2fdcf":
    raise ValueError("wrong rollout")
spec=importlib.util.spec_from_file_location("fixture",p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
distributions=((4,1,1),(2,2,2),(1,1,4))
caps=(None,F(0),F(1,2),F(1))
out=csv.writer(sys.stdout,lineterminator="\n")
out.writerow(("stock","first","priority","decision_rule","volume_cap","ship_a","ship_b","remaining",
  "current_min","current_received","current_min_delta","current_received_delta",
  "second_open_min","second_half_min","second_closed_min","delta_openheavy","delta_equal","delta_closedheavy"))
for stock,first,weight in itertools.product(range(3,7),m.WORLDS,(F(1,2),F(1),F(2))):
    c=m.case(first,stock)
    myopic=m.select(c)
    next_min={s:tuple(m.select(m.case(k,s))[1] for k in m.WORLDS) for s in range(stock+1)}
    def utilities(a):
        return tuple(weight*a[1]+sum(w*u for w,u in zip(d,next_min[a[3]],strict=True))/6 for d in distributions)
    def tie(a):
        return (a[1],a[2],-sum(a[0]),tuple(-x for x in a[0]))
    baseline=utilities(myopic)
    feasible=list(m.feasible(c))
    all_rules=[("myopic",None,myopic)]
    for alg,cap in itertools.product(("nominal","robust"),caps):
        pool=[a for a in feasible if a[1]>=myopic[1] and (cap is None or a[2]>=myopic[2]-cap)]
        a=max(pool,key=lambda a:((utilities(a)[0] if alg=="nominal" else min(utilities(a))),*tie(a)))
        assert cap!=0 or a==myopic
        all_rules.append((alg,cap,a))
    for alg,cap,a in all_rules:
        out.writerow((stock,first,weight,alg,"off" if cap is None else cap,*a[0],a[3],a[1],a[2],a[1]-myopic[1],
            a[2]-myopic[2],*next_min[a[3]],*(v-b for v,b in zip(utilities(a),baseline,strict=True))))
