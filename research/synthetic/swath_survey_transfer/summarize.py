import csv,sys
from collections import defaultdict
from statistics import median
with open(sys.argv[1]) as f:
    groups=defaultdict(dict)
    for r in csv.DictReader(f):
        key=(int(r['ntrain']),r['law'],r['mask'])
        groups[key][r['seed'],r['method']]=tuple(float(r[x]) for x in ('missing_mae','peak_mae','peak_bias'))
fields=('ntrain','law','mask','linear_mae','template_mae','direct_mae','hybrid_mae',
        'hybrid_minus_direct_med','hybrid_minus_template_med','hybrid_win_direct','hybrid_win_template',
        'hybrid_peak_mae','hybrid_peak_bias','direct_peak_mae','direct_peak_bias')
out=csv.writer(sys.stdout,lineterminator='\n');out.writerow(fields)
for (n,l,k),rc in sorted(groups.items()):
    seeds=sorted({x[0] for x in rc})
    assert len(seeds)==8 and len(rc)==32
    fmt=lambda v:f'{v:.6f}'
    main=[fmt(median(rc[s,m][0] for s in seeds)) for m in ('linear','template','direct','hybrid')]
    contrasts=[[rc[s,'hybrid'][0]-rc[s,m][0] for s in seeds] for m in ('direct','template')]
    peak=[fmt(median(rc[s,m][i] for s in seeds)) for m in ('hybrid','direct') for i in (1,2)]
    out.writerow((n,l,k,*main,*(fmt(median(d)) for d in contrasts),*(sum(x<0 for x in d) for d in contrasts),*peak))
