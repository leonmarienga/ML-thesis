"""Check published receipt coherence without requesting any data."""
from copy import deepcopy
from email.utils import parsedate_to_datetime
import hashlib
import json
from pathlib import Path

D=Path(__file__).resolve().parent
SID='USGS-04288000'
STAMPS=('Tue, 09 Jul 2024 13:23:39 GMT','Tue, 09 Jul 2024 13:52:25 GMT')

def need(predicate, message):
    if not predicate:
        raise ValueError(message)

def verify(one,two):
    a,b=[{x['id']:x for x in r['rows']} for r in (one,two)]
    names={'monitoring-locations','time-series-metadata','basin','stage4_tar',
           'f24_obj','f48_obj','f24_idx','f48_idx'}
    for r,emap in zip((one,two),(a,b)):
        need(r['design_sha256']==hashlib.sha256((D/'LOCK.md').read_bytes()).hexdigest(),'changed protocol')
        need(set(emap)==names and len(r['rows'])==len(names),'missing/duplicate job')
        need(all(x['http']==200 for x in r['rows']),'missing 200')
    for n in names-{'time-series-metadata','basin'}:
        need(a[n]==b[n],f'{n} changed across checks')
    for h,s in zip((24,48),STAMPS):
        o,i=b[f'f{h}_obj'],b[f'f{h}_idx']
        need(o['method']=='HEAD' and i['method']=='GET' and i['url']==o['url']+'.idx','not header/text')
        need(o['last-modified']==s and parsedate_to_datetime(s)<=parsedate_to_datetime(i['last-modified']),'unexpected chronology')
        match=i['cumulative_surface_apcp']
        need(match['label']==f'0-{h//24} day acc fcst','wrong accumulation')
        need(0<=match['start']<=match['end_inclusive']<int(o['content-length']) and match['end_inclusive']-match['start']<5_000_000,'bad range')
    for row in (a,b):
        q=[s for s in row['time-series-metadata']['series'] if s.get('statistic_id')=='00011']
        need(len(q)==1,'instantaneous series ambiguous')
        need((q[0]['monitoring_location_id'],q[0]['parameter_code'],q[0]['unit_of_measure'],q[0]['primary'],q[0]['computation_identifier'])==(SID,'00060','ft^3/s','Primary','Instantaneous'),'incompatible station/series')
        need(q[0]['begin_utc'][:10]<'2024-07-09' and q[0]['end_utc'][:10]>'2024-07-12','catalog window not covered')
    need(b['basin']['sha256']==a['basin']['sha256'] and abs(b['basin']['spherical_simplified_area_km2']/360.0083473-1)<.02,'polygon not stable/reasonable')
    need(b['stage4_tar']['method']=='HEAD','Stage IV should be HEAD-only')

if __name__=='__main__':
    first,second=[json.loads((D/name).read_text()) for name in ('receipts.json','receipt-second.json')]
    verify(first,second)
    rowset=deepcopy(second)
    rowset['rows'].append(rowset['rows'][0])
    try:
        verify(first,rowset)
    except ValueError:
        pass
    else:
        raise ValueError('duplicate mutation unexpectedly accepted')
    print('metadata receipt coherence passed; duplicate mutation rejected')
