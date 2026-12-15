import sys,json
from collections import defaultdict
from datetime import timedelta
from decimal import Decimal
from hashlib import file_digest
from select_window import rain_file

def choose(f):
    days=defaultdict(dict)
    step=timedelta(minutes=5)
    for t,d,flag in rain_file(f):
        day=(t-step).replace(hour=0,minute=0,second=0,microsecond=0)
        days[day][t]=(d,flag)
    for start,data in sorted(days.items()):
        clock=[start+i*step for i in range(1,289)]
        if set(clock)!=set(data):continue
        if any(data[t][0] is None or data[t][1] for t in clock): continue
        vals=[data[t][0] for t in clock]
        if sum(vals)<Decimal('20.00'):continue
        hours=[sum(vals[i:i+12]) for i in range(0,288,12)]
        quarts=[sum(vals[i:i+3]) for i in range(0,288,3)]
        assert hours==[sum(quarts[i:i+4]) for i in range(0,96,4)]
        return {'request_start':start.strftime('%Y%m%d'),
                'request_end':(start+timedelta(days=2)).strftime('%Y%m%d'),
                'selection_day_precip_mm':str(sum(vals)),'peak_hour_mm':str(max(hours)),
                'peak_quarter_hour_mm':str(max(quarts)),
                'logger_sha256':file_digest(open(f,'rb'),'sha256').hexdigest()}
    raise SystemExit('no eligible 20 mm development day')
if __name__=='__main__':print(json.dumps(choose(sys.argv[1]),indent=2))
