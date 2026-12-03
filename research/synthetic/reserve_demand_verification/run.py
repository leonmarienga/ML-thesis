"""Exact integer optimization of a two-stage fictional reserve policy."""
import json
from itertools import product

nominal = [(a,a,c) for a,c in product((4,10),repeat=2)]
shifted = [(a,b,a) for a,b in product((4,10),repeat=2)]

def splits(k):
    return [(a,b,k-a-b) for a in range(k+1) for b in range(k-a+1)]

def payoff(a,b,d,y):
    v = [min(4*x+y*z,4*n) for x,z,n in zip(a,b,d)]
    return min(80*s//(4*n) for s,n in zip(v,d)), sum(v)

def signal(d, mode):
    return () if mode == 'none' else d[:1] if mode == 'a' else d

def grouped(mode):
    return {k:[d for d in nominal if signal(d,mode)==k] for k in sorted({signal(d,mode) for d in nominal})}

def subtotal(a,b,dset,y):
    return tuple(map(sum,zip(*(payoff(a,b,d,y) for d in dset))))

def fit(r,y,mode):
    keys = grouped(mode)
    reserve = splits(r)
    candidates = []
    for a in splits(12-r):
        policy = {k:max(reserve,key=lambda b: (subtotal(a,b,ds,y),tuple(-x for x in b))) for k,ds in keys.items()}
        q = tuple(map(sum,zip(*(subtotal(a,policy[k],ds,y) for k,ds in keys.items()))))
        candidates.append((q,a,policy))
    _,a,policy = max(candidates,key=lambda x:(x[0],tuple(-i for i in x[1])))
    fallback = max(reserve,key=lambda b:(subtotal(a,b,nominal,y),tuple(-x for x in b)))
    return a, policy, fallback

def run():
    out = []
    for r,y,mode in [(0,4,'none')]+list(product((2,4),(4,3,2),('none','a','all'))):
        a, policy, fallback = fit(r,y,mode)
        for law,states in [('nominal',nominal),('shifted',shifted)]:
            p = [payoff(a,policy.get(signal(d,mode),fallback),d,y) for d in states]
            f = sum(signal(d,mode) not in policy for d in states)
            out.append(dict(reserve=r,yield_quarters=y,signal=mode,evaluation=law,initial=a,
                            actions=[(k,b) for k,b in sorted(policy.items())],fallback=fallback,
                            off_support=f,coverage_numerator=sum(z[0] for z in p),coverage_denominator=320,
                            total_numerator=sum(z[1] for z in p),total_denominator=16))
    return out

if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
