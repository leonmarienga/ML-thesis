"""Exact score bounds from intersection algebra and an episode state recursion."""
from itertools import product
from pathlib import Path
import json
import sys
import math

def read_iv(xs, finite=False):
    if not isinstance(xs,list) or len(xs)!=2:
        raise ValueError('expected endpoint pair')
    if any(type(x) is not int and (finite or x is not None) for x in xs):
        raise ValueError('expected integer endpoints')
    a,b=xs
    l=-math.inf if a is None else a
    h=math.inf if b is None else b
    if l>h:
        raise ValueError('reversed endpoints')
    return l,h

def feasible(pieces):
    lo=max(p[0] for p in pieces); hi=min(p[1] for p in pieces)
    if lo<hi:
        return True
    if lo!=hi or not -math.inf<lo<math.inf:
        return False
    return not any((lo==p[0] and p[2]) or (hi==p[1] and p[3]) for p in pieces)

def split(iv, inside):
    l,h=iv
    if inside:
        return [(l,h,False,False)]
    return [(-math.inf,l,True,True),(h,math.inf,True,True)]

def row_states(row):
    if set(row)-{'b','c','outcome','hint'} or not {'b','c'}<=set(row):
        raise ValueError('unknown or missing row fields')
    b=read_iv(row['b'],True);c=read_iv(row['c'],True)
    l,h=read_iv(row.get('outcome',[None,None]))
    domain=(l,h,False,False)
    return {(i,j) for i,j in product((0,1),repeat=2)
            if any(feasible([domain,p,q]) for p in split(b,i) for q in split(c,j))}

def episode_states(rows):
    if not isinstance(rows,list) or not rows:
        raise ValueError('empty episode')
    states={(1,1)}
    for row in rows:
        states={(a&i,b&j) for a,b in states for i,j in row_states(row)}
    return states

def summary(dataset):
    if not isinstance(dataset,list) or not dataset:
        raise ValueError('empty roster')
    ids=set(); details=[]; scores={0}; naive=[0,0]
    for ep in dataset:
        if set(ep)!={'id','rows'} or type(ep['id']) is not str or not ep['id'] or ep['id'] in ids:
            raise ValueError('bad episode ID or fields')
        ids.add(ep['id'])
        states=episode_states(ep['rows'])
        diffs={b-a for a,b in states}
        a,b=map(list,zip(*states))
        marginal=[min(b)-max(a),max(b)-min(a)]
        naive=[x+y for x,y in zip(naive,marginal)]
        scores={x+y for x in scores for y in diffs}
        details.append({'id':ep['id'],'states':sorted(map(list,states)),
                        'differences':sorted(diffs),'separate_marginals':marginal})
    return {'episode_count':len(ids),'episodes':details,'attainable_paired_numerators':sorted(scores),
            'paired_numerator_endpoints':[min(scores),max(scores)],
            'separate_marginal_numerator_endpoints':naive}

if __name__=='__main__':
    print(json.dumps(summary(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
