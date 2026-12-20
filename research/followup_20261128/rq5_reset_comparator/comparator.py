import itertools,json
from fractions import Fraction
from pathlib import Path

def run(source):
    assert source['scope']=='fictional_reset_only'
    assert source['controller']=='demo-leximin-v1'
    results=[]
    for key,stock,demand,cap,weight in source['cases']:
        n=len(demand)
        assert n and n==len(cap)==len(weight) and all(d>0 for d in demand)
        assert stock>=0 and all(c>=0 for c in cap)
        hi=[min(d,c) for d,c in zip(demand,cap)]
        def quality(v):
            return (tuple(sorted(Fraction(x,d) for x,d in zip(v,demand))),
                    sum(x*w for x,w in zip(v,weight)),sum(v),tuple(-x for x in v))
        feasible=[v for v in itertools.product(*(range(x+1) for x in hi)) if sum(v)<=stock]
        plan=max(feasible,key=quality)
        greedy=[0]*n
        for i in sorted(range(n),key=lambda i:(-weight[i],i)):
            greedy[i]=min(stock-sum(greedy),hi[i])
        def metrics(v):
            return {'plan':list(v),'total':sum(v),'minimum':str(quality(v)[0][0])}
        results.append({'case':key,'candidate_count':len(feasible),
                        'comparator':metrics(plan),'greedy':metrics(greedy)})
    assert len({r['case'] for r in results})==len(results)==4
    return results

if __name__=='__main__':
    print(json.dumps(run(json.loads(Path('cases.json').read_text())),indent=2))
