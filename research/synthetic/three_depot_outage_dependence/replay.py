from itertools import product
import json
states=list(product((0,1),repeat=3))
plans=[(a,b,8-a-b) for a in range(9) for b in range(9-a)]
anchors=((4,4,0),(3,3,2),(2,2,4))
def serve(plan,state,cap):
 a,b,c=plan
 u,v,w=state
 local_a=min(a,4)*(1-u)
 local_b=min(b,4)*(1-v)
 supply=min(c,cap)*(1-w)
 options=[]
 for x in range(min(4-local_a,supply)+1):
  for y in range(min(4-local_b,supply-x)+1):
   aa,bb=local_a+x,local_b+y
   options.append((min(aa,bb),aa+bb))
 return max(options)
def metrics(scores,t):
 weights=[4+t*(-1)**sum(s) for s in states]
 return tuple(sum(w*f(row) for w,row in zip(weights,scores)) for f in (lambda r:r[1],lambda r:r[0],lambda r:int(r[0]>=2)))
rows=[]
for cap in (3,4):
 for t in range(-4,5):
  d={a:metrics([serve(a,s,cap) for s in states],t) for a in plans}
  best=[max(x[k] for x in d.values()) for k in range(3)]
  rows.append({'central_cap':cap,'parity_t':t,'best_numerators':best,
    'best_plans':[[a for a,v in d.items() if v[k]==best[k]] for k in range(3)],
    'fixed_440_332_224':[d[a] for a in anchors],
    'all_plans':[[*a,*v] for a,v in d.items()]})
print(json.dumps({'denominator':32,'plan_count':len(plans),'rows':rows},separators=(',',':')))
