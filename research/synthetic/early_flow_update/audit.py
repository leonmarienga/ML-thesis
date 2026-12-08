from itertools import product
from math import isclose
from statistics import mean
import json

assumed_rates=(.60,.20)
domain={'nominal':((.60,.20),0.,1.),
        'biased_sensor':((.60,.20),.12,1.),
        'kernel_shift':((.45,.12),0.,1.),
        'assumed_volume_low':((.60,.20),0.,.75)}
def curve(total,w,rates):
    return [sum(total*q*r*(1-r)**t for q,r in zip((w,1-w),rates)) for t in range(6)]
def reference(total,w,rates):
    x,y=total*w,total-total*w
    a,b=rates
    ans=[]
    for _ in range(6):
        x1,y1=x*(1-a),y*(1-b)
        ans.append((x-x1)+(y-y1))
        x,y=x1,y1
    assert isclose(sum(ans)+x+y,total,abs_tol=1e-11)
    return ans

def close(a,b):
    assert all(isclose(x,y,rel_tol=0,abs_tol=1e-11) for x,y in zip(a,b))
    return len(a)

res={}
checks=0
for name,(truth_rates,bias,scale) in domain.items():
    data={k:[] for k in ('prior_half','direct','shrink_half')}
    for vol,i,j in product(range(20,91,10),range(9),(-1,0,1)):
        mix=i/8
        truth=curve(vol,mix,truth_rates)
        checks+=close(truth,reference(vol,mix,truth_rates))
        observed=truth[0]+vol*(bias+.04*j)
        assumed=vol*scale
        m=min(1,max(0,(observed/assumed-.20)/.40))
        # Alternative calculation in volume space: fast release is the excess
        # first-bin mass remaining after the all-slow contribution.
        ref_m=min(assumed,max(0,(observed-assumed*.20)/(.60-.20)))/assumed
        assert isclose(m,ref_m,abs_tol=1e-12)
        for model,w in [('prior_half',.5),('direct',m),('shrink_half',(.5+m)/2)]:
            pred=curve(assumed,w,assumed_rates)
            checks+=close(pred,reference(assumed,w,assumed_rates))
            dif=[a-b for a,b in zip(pred[1:],truth[1:])]
            data[model].append((mean(map(abs,dif)),abs(sum(dif)),sum(dif)))
    res[name]={k:{'episodes':len(v),'bin_mae':round(mean(x[0] for x in v),6),
                  'future_volume_mae':round(mean(x[1] for x in v),6),
                  'future_volume_bias':round(mean(x[2] for x in v),6)} for k,v in data.items()}
assert all(x['episodes']==216 for y in res.values() for x in y.values())
print(json.dumps({'scores':res,'independent_curve_cells':checks,
  'passes_all_domain_gate':{k:all(x[k]['bin_mae']<x['prior_half']['bin_mae'] for x in res.values()) for k in ('direct','shrink_half')}},indent=2))
