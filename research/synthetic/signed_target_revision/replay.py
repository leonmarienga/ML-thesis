"""Exact signed-adjustment sensitivity; standard library only."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

rows=[('A',5,6,4,-2,2),('A',4,5,3,-1,2),('B',6,5,7,-2,1),
      ('B',7,6,8,-1,2),('C',22,18,27,-5,7)]
groups={k:[i for i,r in enumerate(rows) if r[0]==k] for k in 'ABC'}
scenarios={'row_only':{},'net_zero_AB':{'A':0,'B':0},'net_mixed_AB':{'A':2,'B':-1},
           'net_mixed_C_zero':{'A':2,'B':-1,'C':0},'net_mixed_C_plus7':{'A':2,'B':-1,'C':7},
           'contradiction':{'A':8}}

def err(i,r):
    _,early,u,v,_,_=rows[i]
    y=early+r
    assert y>=0
    return abs(u-y)-abs(v-y)

def weights(kind,i):
    if kind=='declaration': return Fraction(1,5)
    k=rows[i][0]
    if kind=='omit_C' and k=='C': return Fraction(0)
    n=2 if kind=='omit_C' else 3
    return Fraction(1,n*len(groups[k]))

def delta(kind, rs):
    return sum(weights(kind,i)*err(i,r) for i,r in enumerate(rs))

grid=[range(r[-2],r[-1]+1) for r in rows]
assert len(list(product(*grid)))==4160
data={}
for name,net in scenarios.items():
    scope=[rs for rs in product(*grid) if all(sum(rs[i] for i in groups[k])==s for k,s in net.items())]
    group_states={k:[rs for rs in product(*(grid[i] for i in idx))
                     if k not in net or sum(rs)==net[k]] for k,idx in groups.items()}
    count=1
    for states in group_states.values(): count*=len(states)
    assert count==len(scope)
    if not scope:
        assert name=='contradiction'
        data[name]={'states':0,'status':'infeasible'}
        continue
    out={'states':len(scope),'metrics':{}}
    for kind in ('episode','declaration','omit_C'):
        # Exhaustive row-level witnesses.
        scores=[(delta(kind,rs),rs) for rs in scope]
        lo=min(scores)
        hi=max(scores)
        # Independent envelope over the product of episode-level attainable values.
        local=[[(sum(weights(kind,i)*err(i,r) for i,r in zip(groups[k], rs)))
                for rs in group_states[k]] for k in groups]
        assert sum(map(min,local))==lo[0] and sum(map(max,local))==hi[0]
        out['metrics'][kind]={'early':str(delta(kind,[0]*5)),'min':str(lo[0]),'max':str(hi[0]),
                             'min_witness':lo[1],'max_witness':hi[1]}
    tail=[sum(row[1]+r>=5 for row,r in zip(rows,rs)) for rs in scope]
    out['count_breakdown_y_ge_5']=[min(tail),max(tail)]
    data[name]=out
Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
for k,v in data.items():
    print(k,v['states'],[tuple(m[x] for x in ('early','min','max'))
                          for m in v.get('metrics',{}).values()],v.get('count_breakdown_y_ge_5'))
