from collections import defaultdict, Counter
from itertools import product
import csv,json
from statistics import mean

def check():
    with open('ledger.csv',newline='') as f:
        rows=list(csv.DictReader(f))
    groups=defaultdict(dict)
    for z in rows:
        h=tuple(int(z[k]) for k in ('a','b'))
        p=tuple(int(z[f'r{i}']) for i in range(6))
        assert p not in groups[h]
        groups[h][p]=z
    assert set(groups)==set(product((3,6,9),repeat=2))
    def conv(x,L,k):
        # For zero inputs after bin six, output decays, so the maximum is in bins 0–5.
        return max(sum(k*max(x[j]-L,0)*(1-k)**(t-j) for j in range(t+1)) for t in range(6))
    scores=defaultdict(lambda:defaultdict(list))
    geometry=[]
    for h,group in groups.items():
        assert len(group)==(h[0]+1)*(h[0]+2)*(h[1]+1)*(h[1]+2)//4
        peaks={p:conv(p,.5,.5) for p in group}
        uniform=conv((h[0]//3,)*3+(h[1]//3,)*3,.5,.5)
        narrow=0
        for p,z in group.items():
            assert min(p)>=0 and (sum(p[:3]),sum(p[3:]))==h
            v=[y for x,y in peaks.items() if (x[0],x[3])==(p[0],p[3])]
            bounds=[(uniform,uniform),(min(peaks.values()),max(peaks.values())),(min(v),max(v))]
            assert bounds==[(float(z[k]),float(z[l])) for k,l in
                            [('uniform','uniform'),('cl','ch'),('fl','fh')]]
            narrow+=bounds[2][1]-bounds[2][0]<bounds[1][1]-bounds[1][0]
            for world,L,k in [('nominal',.5,.5),('slow',.5,.25),('highloss',1.5,.5)]:
                y=conv(p,L,k)
                assert y==float(z[world])
                for method,(lo,hi) in zip(('uniform','coarse','finer'),bounds):
                    call='yes' if lo>=3 else 'no' if hi<3 else 'abstain'
                    decision=(('false_alarm' if y<3 else 'true_alert') if call=='yes'
                              else ('miss' if y>=3 else 'true_clear') if call=='no' else 'abstain')
                    scores[world,method][h].append((lo<=y<=hi,hi-lo,decision,abs(y-uniform)))
        geometry.append({'totals':h,'n':len(group),'coarse_bounds':[min(peaks.values()),max(peaks.values())],
                         'strictly_narrower':narrow})
    summary={}
    for (w,m),g in scores.items():
        flat=[r for v in g.values() for r in v]
        summary[f'{w}/{m}']={'coverage_count':sum(r[0] for r in flat),
                    'equal_cohort_coverage':mean(mean(r[0] for r in v) for v in g.values()),
                    'mean_width':mean(r[1] for r in flat),
                    'equal_cohort_mean_width':mean(mean(r[1] for r in v) for v in g.values()),
                    'calls':dict(Counter(r[2] for r in flat)),
                    'uniform_mae':mean(r[3] for r in flat),
                    'equal_cohort_uniform_mae':mean(mean(r[3] for r in v) for v in g.values())}
    print(json.dumps({'checked_cases':len(rows),'geometry':geometry,'results':summary},indent=2,sort_keys=True))
if __name__=='__main__':
    check()
