"""Fictional RQ5 advice classification; exact shared scorer, no participant data."""
from fractions import Fraction
from itertools import product
import json
from score_dispatch import Case, score

OPEN={'need':[[100,100,100]],'stock':[300],'route':[100,100,100],'handling':300,
      'cargo':[1],'volume':[1],'weight':[1],'arrival_bp':[[10000,10000,10000]]}
CASES = {'open':OPEN,'stock':{**OPEN,'stock':[200]},'closed':{**OPEN,'route':[0,100,100]},
         'yield':{**OPEN,'arrival_bp':[[5000,10000,10000]]}}
VALID={k:Case.from_dict(v) for k,v in CASES.items()}
TOL=Fraction(1,100)

def eval_plan(key, q):
    result=score(VALID[key],{'state':'submitted','shipments':[list(q)]} if q is not None else {'state':'missing'})
    if not result['feasible']:return result['feasible'],None
    total=Fraction(*result['weighted_delivered'])/300
    floor=Fraction(*result['primary'])
    vulnerable=Fraction(q[0]*CASES[key]['arrival_bp'][0][0],1_000_000)
    return True,(total,floor,vulnerable)

def reference_eval(key, q):
    if q is None:return None,None
    x,y,z=q
    if min(x,y,z)<0:return False,None
    if key=='stock' and x+y+z>200:return False,None
    if key=='closed' and x!=0:return False,None
    if max(x,y,z)>100:return False,None
    supply=(x, y*2, z*2) if key=='yield' else (x*2,y*2,z*2)
    return True,(Fraction(sum(supply),600),Fraction(min(supply),200),Fraction(supply[0],200))

def opportunity(initial,offer,final,key):
    a,x=eval_plan(key,initial)
    b,y=eval_plan(key,offer)
    c,z=eval_plan(key,final)
    if a is None or b is None: kind='unscored-opportunity'
    elif not a:kind='invalid-initial'
    elif not b:kind='infeasible-offer'
    else:
        d=[n-m for m,n in zip(x,y)]
        raise_=any(w>TOL for w in d)
        fall=any(w< -TOL for w in d)
        kind='trade-off' if raise_ and fall else 'helpful' if raise_ else 'harmful' if fall else 'equivalent'
    if c is None: response='missing-final'
    elif not c:response='invalid-final'
    elif a is None or b is None:response='unscored-opportunity'
    elif initial==offer:response='already-matched' if final==initial else 'changed-from-match'
    elif final==offer:response='exact-adoption'
    elif final==initial:response='unchanged'
    else:response='other-revision'
    change=tuple(w-v for w,v in zip(z,x)) if x is not None and z is not None else None
    return kind,response,change

base=(60,60,60)
offers=[(70,)*3,(67,)*3,(52,)*3,(48,)*3,base]
output={}
for name, take in {'accept_helpful':{0,1},'accept_harmful':{2,3}}.items():
    rows=[opportunity(base,q,q if i in take else base,'open') for i,q in enumerate(offers)]
    assert sum(r[1]=='exact-adoption' for r in rows)==2
    assert sum(r[1]=='already-matched' for r in rows)==1
    avg=100*sum(r[2][0] for r in rows)/len(rows)
    assert avg==(Fraction(17,5) if name=='accept_helpful' else -4)
    output[name]={'all_visits':5,'distinct_opportunities':4,'exact_adoptions':2,
                  'adopted_helpful':sum(r[:2]==('helpful','exact-adoption') for r in rows),
                  'adopted_harmful':sum(r[:2]==('harmful','exact-adoption') for r in rows),
                  'mean_total_coverage_change_pp':str(avg)}

controls=[
 ('trade-off',base,(55,72,72),(58,66,66),'open',('trade-off','other-revision')),
 ('equal score not same plan',(60,55,65),(60,65,55),(60,65,55),'open',('equivalent','exact-adoption')),
 ('equal score already matched',base,base,base,'open',('equivalent','already-matched')),
 ('infeasible stock offer',base,(80,80,80),base,'stock',('infeasible-offer','unchanged')),
 ('closed route', (0,60,60),(20,60,60),(20,60,60),'closed',('infeasible-offer','invalid-final')),
 ('missing final',base,(70,)*3,None,'open',('helpful','missing-final')),
 ('missing initial',None,(70,)*3,base,'open',('unscored-opportunity','unscored-opportunity')),
 ('tolerance inclusive',base,(61,)*3,base,'open',('equivalent','unchanged')),
]
for _,a,b,c,k,expected in controls:
    assert opportunity(a,b,c,k)[:2]==expected
parity=0
plans=set(product(range(0,101,20),repeat=3))|{base,*offers,None}
for _,a,b,c,_,_ in controls:plans.update((a,b,c))
for key in CASES:
    for q in plans:
        assert eval_plan(key,q)==reference_eval(key,q), (key,q)
        parity+=1
print(json.dumps({'scripted':output,'controls':[r[0] for r in controls],'exact_shared_scorer_checks':parity},indent=2))
