"""Harvard Forest metadata checks and fictional clock/flag regressions."""
from datetime import datetime,timedelta,timezone
from decimal import Decimal
from math import radians,cos,sin,asin,sqrt
from zoneinfo import ZoneInfo
import json

gauge=(42.53311,-72.18968)
outlets={'Nelson Big':(42.53478,-72.18655),'Nelson Little':(42.53363,-72.18602),
         'Arthur Lower':(42.53909,-72.17213),'Arthur Upper':(42.54295,-72.17659)}
def km(p,q):
    x,y=map(radians,p)
    a,b=map(radians,q)
    return 2*6371.0088*asin(sqrt(sin((a-x)/2)**2+cos(x)*cos(a)*sin((b-y)/2)**2))

EST=timezone(timedelta(hours=-5))
UTC=timezone.utc
def end(s):
    t=datetime.fromisoformat(s)
    if t.tzinfo or t.minute%15 or t.second or t.microsecond:
        raise ValueError('not a naive quarter-hour label')
    return t.replace(tzinfo=EST).astimezone(UTC)
def normalize(rows):
    seen={}
    for ts,val,flag in rows:
        stamp=end(ts)
        if stamp in seen:
            raise ValueError('duplicate key')
        # Blank means candidate for admission; real coding must be checked first.
        val=None if flag or val in ('NA','') else Decimal(val)
        if val is not None and (not val.is_finite() or val<0):
            raise ValueError('not a valid physical value')
        seen[stamp]=val
    return seen
def hourly(rows,stop):
    cuts=[stop-timedelta(minutes=k*15) for k in (3,2,1,0)]
    v=[rows.get(k) for k in cuts]
    return None if any(x is None for x in v) else sum(v)
def main():
    summer='2024-07-01T12:00'
    standard=end(summer)
    wrong=datetime.fromisoformat(summer).replace(tzinfo=ZoneInfo('America/New_York')).astimezone(UTC)
    assert standard-wrong==timedelta(hours=1)
    assert end('2024-01-01T12:00').hour==17
    close=end('2024-07-02T00:00')
    r=[('2024-07-01T23:15','1.0',''),('2024-07-01T23:30','0.0',''),
       ('2024-07-01T23:45','2.0',''),('2024-07-02T00:00','3.0',''),
       ('2024-07-02T00:15','50.0','')]
    assert hourly(normalize(r),close)==6 and hourly(normalize(r[1:]),close) is None
    for flag in ('Q','E','M','?'):
        suspect=r[:2]+[(r[2][0],r[2][1],flag)]+r[3:]
        assert hourly(normalize(suspect),close) is None
    assert hourly(normalize(r[:2]+[(r[2][0],'NA','')]+r[3:]),close) is None
    for bad in (r+[r[1]],[(r[0][0],'-1','')],[('2024-07-01T23:13','1','')]):
        try:
            normalize(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid fixture was admitted')
    print(json.dumps({'provider_metadata_gauge_to_outlet_km':{k:round(km(gauge,p),3) for k,p in outlets.items()},
                      'fictional_fixed_EST_example_UTC':standard.isoformat(),
                      'incorrect_DST_mapping_UTC':wrong.isoformat(),
                      'fixture_midnight_hour_mm':'6.0'},indent=2))
if __name__=='__main__': main()
