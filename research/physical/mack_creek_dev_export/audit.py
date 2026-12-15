import csv, json, hashlib
from pathlib import Path
from collections import Counter
from datetime import datetime, timedelta
from decimal import Decimal as D

start=datetime.fromisoformat('2019-10-01 00:00:00')
end=datetime.fromisoformat('2019-10-02 00:00:00')
keys={start+timedelta(minutes=5*i) for i in range(1,289)}
def read(path, source):
    result={}
    with open(path, newline='') as f:
        if source=='GSMACK_114':
            f.readline(); f.readline()
        r=csv.DictReader(f)
        if source=='GSMACK_114':
            next(r); next(r)
        for row in r:
            k=datetime.fromisoformat(row['Date' if source=='GSMACK_114' else 'DATE_TIME'])
            if source=='GSMACK_114' and not start<k<=end:
                if k>end:
                    break
                continue
            assert start<k<=end
            assert row['Site' if source=='GSMACK_114' else 'SITECODE']==source
            assert k not in result
            result[k]=row
    assert set(result)==keys
    return result
def dec(v):
    d=D(v)
    assert d.is_finite() and d>=0
    return d
def run():
    paths=['main.csv','fish.csv','logger.csv']
    main,fish,rain=[read(f,s) for f,s in zip(paths,['GSWSMA','GSWSMF','GSMACK_114'])]
    ordered=sorted(keys)
    q=[dec(main[k]['INST_Q'])+dec(fish[k]['INST_Q']) for k in ordered]
    p=[dec(rain[k]['PRECIP_TOT_870_0_02']) for k in ordered]
    hourly=[sum(p[i:i+12]) for i in range(0,len(p),12)]
    quarter=[sum(p[i:i+3]) for i in range(0,len(p),3)]
    assert hourly==[sum(quarter[i:i+4]) for i in range(0,len(quarter),4)]
    print(json.dumps({
        'input_sha256':{f:hashlib.file_digest(Path(f).open('rb'),'sha256').hexdigest() for f in paths},
        'naive_labels_intersection':len(ordered),'window_first_label':str(ordered[0]),'window_last_label':str(ordered[-1]),
        'main_est':dict(Counter(r['EST_CODE'] for r in main.values())),
        'fish_est':dict(Counter(r['EST_CODE'] for r in fish.values())),
        'main_rating':dict(Counter(r['EQN_SET_CODE'].strip() for r in main.values())),
        'fish_rating':dict(Counter(r['EQN_SET_CODE'].strip() for r in fish.values())),
        'rain_flags':dict(Counter(r['Flag_PRECIP_TOT_870_0_02'] for r in rain.values())),
        'rain_total_mm':str(sum(p)),'positive_five_minute_rain':sum(x>0 for x in p),
        'provisional_component_sum_bounds_cfs':list(map(str,[min(q),max(q)])),
        'quarter_hour_bins':len(quarter),'hour_bins':len(hourly)}, indent=2, sort_keys=True))
if __name__=='__main__':
    run()
