"""Design arithmetic only: no participant or training data."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json

from score_dispatch import Case, score

# Need, stock, route, handling, planned/realized arrival basis points.
CARDS = {
 'A': ([4, 4],5,[4,4],5,[10000,5000]),
 'B': ([2, 4],4,[3,4],4,[10000,10000]),
 'C': ([4, 2],5,[4,3],4,[7500,10000]),
 'D': ([3, 3],3,[3,3],3,[10000,10000]),
}
BLOCKS = [('A','B'),('B','A'),('C','D'),('D','C')]
TYPE = ('adopt0','adopt1','unchanged','alternative')
U = ((1,1),(0,2),(2,0),(1,1))
MASKS = {
 'none': (),
 'adopters': ('adopt0','adopt1'),
 'unchanged_only': ('unchanged',),
 'all': TYPE,
 'adverse': TYPE,
}

def make(name):
    need,stock,route,handle,bp=CARDS[name]
    return Case.from_dict(dict(need=[need],stock=[stock],route=route,handling=handle,
         cargo=[1],volume=[1],weight=[1],arrival_bp=[bp]))

def scored(case, action):
    return score(case,dict(state='submitted',shipments=[list(action)]))

def feasible(case, action):
    r=scored(case,action)
    assert r['feasible']
    return F(*r['primary'])

def independent_ai(case):
    best=None
    for action in product(range(case.stock[0]+1),repeat=2):
        r=scored(case,action)
        if r['feasible']:
            key=(F(*r['primary']), F(*r['weighted_delivered']),-sum(action),tuple(-x for x in action))
            if best is None or key>best[0]:
                best=(key,action)
    return best[1]

def build():
    bank={n:independent_ai(make(n)) for n in CARDS}
    rows=[]
    for b,cards in enumerate(BLOCKS):
        for i,t in enumerate(TYPE):
            for pos,n in enumerate(cards):
                c=make(n)
                h=bank[n] if i<2 else U[i] if i==2 else (0,2)
                rows.append(dict(block=b,type=t,position=pos,case=n,u=list(U[i]),h=list(h),ai=list(bank[n]),
                   u_score=str(feasible(c,U[i])),h_score=str(feasible(c,h)),ai_score=str(feasible(c,bank[n]))))
    return dict(cards=CARDS,rows=rows,carry_masks=MASKS)

def mean(v):
    v=list(v)
    assert v
    return sum(v,F())/len(v)

def audit(ledger):
    y={(r['block'],TYPE.index(r['type']),r['position']):(F(r['u_score']),F(r['h_score'])) for r in ledger['rows']}
    direct=mean(h-u for u,h in y.values())
    first=mean(h-u for (b,i,p),(u,h) in y.items() if p==0)
    ai=mean(F(r['ai_score']) for r in ledger['rows'])
    sums={}
    assignments=list(product(tuple(combinations(range(4),2)),repeat=4))
    for name,mask in MASKS.items():
        def after(i,u,h):
            if TYPE[i] not in mask: return u
            return F() if name=='adverse' else h
        carry=mean(after(i,u,h)-u for (b,i,p),(u,h) in y.items() if p==1)
        paths=[]
        for a in assignments:
            par, cross, first_path = F(), F(), F()
            for (b,i,p),(u,h) in y.items():
                exposed_first=i in a[b]
                par += h if exposed_first else -u
                if p==0:
                    first_path += h if exposed_first else -u
                    cross += h if exposed_first else -u
                else:
                    cross += -after(i,u,h) if exposed_first else h
            paths.append((par/16,cross/16,first_path/8))
        cols=list(zip(*paths))
        assert mean(cols[0])==direct and mean(cols[1])==direct-carry/2 and mean(cols[2])==first
        sums[name]=dict(second_carry=str(carry),parallel=[str(x) for x in (min(cols[0]),mean(cols[0]),max(cols[0]))],
                         crossover=[str(x) for x in (min(cols[1]),mean(cols[1]),max(cols[1]))],
                         first_period=[str(x) for x in (min(cols[2]),mean(cols[2]),max(cols[2]))])
    return dict(assignments=len(assignments),rows=len(y),direct=str(direct),ai_descriptive_mean=str(ai),summary=sums)

if __name__=='__main__':
    ledger=build()
    print(json.dumps({'ledger':ledger,'analysis':audit(ledger)},sort_keys=True,indent=2))
