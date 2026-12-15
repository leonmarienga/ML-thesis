from datetime import datetime,timedelta
from decimal import Decimal,InvalidOperation
from itertools import islice
from collections import defaultdict
import csv,hashlib,json,sys

def rain_file(filename):
    with open(filename,newline='') as f:
        cr=csv.DictReader(islice(f,2,None))
        next(cr); next(cr)
        found=set()
        for row in cr:
            assert row['Site']=='GSMACK_114'
            t=datetime.fromisoformat(row['Date'])
            assert t not in found
            found.add(t)
            x=row['PRECIP_TOT_870_0_02']
            try:
                d=Decimal(x)
                if not d.is_finite() or d<0:d=None
            except InvalidOperation:
                d=None
            yield t,d,row['Flag_PRECIP_TOT_870_0_02']

def choose(filename):
    h=defaultdict(dict)
    step=timedelta(minutes=5)
    for t,d,f in rain_file(filename):
        end=t.replace(minute=0,second=0,microsecond=0)
        if end<t:end+=timedelta(hours=1)
        h[end][t]=(d,f)
    for end,bucket in sorted(h.items()):
        tim=[end-i*step for i in range(11,-1,-1)]
        if set(tim)!=set(bucket):continue
        if any(bucket[t][0] is None or bucket[t][1]!='' for t in tim):continue
        ds=[bucket[t][0] for t in tim]
        if sum(ds)<Decimal('10.00'):continue
        start=tim[0].replace(hour=0,minute=0,second=0,microsecond=0)
        return {'trigger_end_label':str(end),'request_start':start.strftime('%Y%m%d'),
                'request_end':(start+timedelta(days=2)).strftime('%Y%m%d'),
                'trigger_hour_mm':str(sum(ds)),
                'trigger_quarters_mm':[str(sum(ds[i:i+3])) for i in range(0,12,3)],
                'logger_sha256':hashlib.file_digest(open(filename,'rb'),'sha256').hexdigest()}
    raise SystemExit('no complete eligible hour')
if __name__=='__main__':print(json.dumps(choose(sys.argv[1]),indent=2))
