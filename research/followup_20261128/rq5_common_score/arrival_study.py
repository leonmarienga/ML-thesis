"""Run the prespecified fictional arrival-scenario comparison."""
import csv
from fractions import Fraction as F
from itertools import product
from sys import stdout
from dp_comparator import solve
from score_dispatch import Case,score

STOCK=(3,5,7,9)
P=(F(1,2),F(3,4),F(9,10))
LOSS=(2500,5000)

def case(stock, a):
    return Case.from_dict(dict(need=[[8,8]],stock=[stock],route=[7,7],handling=stock,cargo=[1],volume=[1],weight=[1],arrival_bp=[list(a)]))

def env(q):
    return dict(state="submitted",shipments=[list(q)])

def objective(c,q):
    r=score(c,env(q))
    if r["feasible"] is not True:
        raise ValueError("candidate unexpectedly infeasible")
    return F(*r["primary"]), F(*r["weighted_delivered"])

def weights(a,b,p): return p*a+(1-p)*b

def packet(n, low, p):
    states=[case(n,(low,10_000)),case(n,(10_000,low))]
    options=[q for q in product(range(8),repeat=2) if sum(q)<=n]
    values={q:tuple(objective(c,q) for c in states) for q in options}
    def rule(v,strategy):
        (x,d),(y,e)=v
        if strategy=="expected_minimum":
            return weights(x,y,p),weights(d,e,p)
        if strategy=="worst_world":
            return min(x,y),min(d,e)
        return min(weights(x,y,k) for k in (P[0],P[-1])),min(weights(d,e,k) for k in (P[0],P[-1]))
    def opt(strategy):
        def rank(q):
            x,d=rule(values[q],strategy)
            return -x,-d,sum(q),q
        return min(options,key=rank)
    def plan(c):
        return tuple(solve(c)["submission"]["shipments"][0])
    def exact_int(x):
        if x.denominator!=1:
            raise ValueError("mean arrival not at basis-point precision")
        return int(x)
    mean=(exact_int(weights(low,10_000,p)),exact_int(weights(10_000,low,p)))
    policies={k:(opt(k),)*2 for k in ("expected_minimum","worst_world","ambiguity_robust")}
    policies.update(nominal=(plan(case(n,(10_000,10_000))),)*2,plug_in_mean=(plan(case(n,mean)),)*2,oracle=tuple(map(plan,states)))
    for key, (a,b) in sorted(policies.items()):
        scores=(values[a][0],values[b][1])
        yield dict(stock=n,arrival_bp=low,forecast_p=str(p),policy=key,world_1_plan=f"{a[0]}:{a[1]}",
                   world_2_plan=f"{b[0]}:{b[1]}",world_1=str(scores[0][0]),world_2=str(scores[1][0]),
                   world_1_delivered=str(scores[0][1]),world_2_delivered=str(scores[1][1]))

def rows():
    for n,low,p in product(STOCK,LOSS,P): yield from packet(n,low,p)

if __name__=="__main__":
    it=iter(rows())
    first=next(it)
    w=csv.DictWriter(stdout,fieldnames=list(first),lineterminator="\n")
    w.writeheader()
    w.writerow(first)
    w.writerows(it)
