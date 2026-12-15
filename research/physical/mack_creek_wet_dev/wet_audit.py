import csv,json
from collections import Counter
from datetime import datetime,timedelta
from decimal import Decimal as D
from hashlib import file_digest
from select_window import rain_file
from select_day import choose

def flow(name,site):
    out={}
    for r in csv.DictReader(open(name,newline='')):
        t=datetime.fromisoformat(r['DATE_TIME'])
        assert t not in out and r['SITECODE']==site and r['FORMAT']=='5'
        out[t]=r
    return out

def total(xs,n):
    return [sum(xs[i:i+n]) for i in range(0,len(xs),n)]

def run(logger):
    s=choose(logger)
    start,end=(datetime.strptime(s[k],'%Y%m%d') for k in ('request_start','request_end'))
    keys=[start+i*timedelta(minutes=5) for i in range(1,int((end-start).total_seconds()/300)+1)]
    day=len(keys)//2
    a,b=flow('main.csv','GSWSMA'),flow('fish.csv','GSWSMF')
    rain={t:(d,f) for t,d,f in rain_file(logger) if start<t<=end}
    assert set(a)==set(b)==set(rain)==set(keys)
    p=[rain[t][0] for t in keys]
    assert all(v is not None and not rain[t][1] for t,v in zip(keys,p))
    assert total(p,12)==total(total(p,3),4)
    q=[D(a[t]['INST_Q'])+D(b[t]['INST_Q']) for t in keys]
    assert all(v.is_finite() and v>=0 for v in q)
    print(json.dumps({'selection':s,'matched_naive_labels':len(keys),
      'start_first_label':str(keys[0]),'end_last_label':str(keys[-1]),
      'component_hashes':{f:file_digest(open(f,'rb'),'sha256').hexdigest() for f in ('main.csv','fish.csv')},
      'flow_flags':{site:dict(Counter(r['EST_CODE'] for r in data.values())) for site,data in [('GSWSMA',a),('GSWSMF',b)]},
      'rating_codes':{site:dict(Counter(r['EQN_SET_CODE'].strip() for r in data.values())) for site,data in [('GSWSMA',a),('GSWSMF',b)]},
      'rain_mm_by_day':[str(v) for v in total(p,day)],'exact_bin_mass_check':True,
      'quarter_hour_bins':len(p)//3,'hour_bins':len(p)//12,
      'component_sum_min_max_cfs':list(map(str,[min(q),max(q)])),
      'component_max_label':str(keys[q.index(max(q))])},indent=2,sort_keys=True))
if __name__=='__main__':
    import sys
    run(sys.argv[1])
