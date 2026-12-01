"""Metadata-only probe; never acquires value collections or binary archive bodies."""
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
import hashlib
import math
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

D=Path(__file__).resolve().parent
SID='USGS-04288000'
OGC='https://api.waterdata.usgs.gov/ogcapi/v0/collections/'
S3='https://noaa-hrrr-bdp-pds.s3.amazonaws.com/hrrr.20240709/conus/'
NAME='hrrr.t12z.wrfsfcf'
VX={'2024-07-09T12:00:00+00:00','2024-07-09T18:00:00+00:00'}
STAGE='https://water.noaa.gov/resources/downloads/precip/stageIV/2024/07/11/ncep_stage_iv_source_files_20240711.tar'
LOCK_SHA='66fa7b01cda672e5fa961a8fe33595cde082539f89b8a281f44fdf311c3f384b'
GEOM='https://api.water.usgs.gov/nldi/linked-data/nwissite/'+SID+'/basin?f=json&simplified=true'
USGS={'monitoring-locations': OGC+'monitoring-locations/items/'+SID+'?f=json',
      'time-series-metadata':OGC+'time-series-metadata/items?'+urlencode({'f':'json','monitoring_location_id':SID,'parameter_code':'00060','limit':12,'skipGeometry':'true'})}
JOBS={**{k:(v,'GET',65536) for k,v in USGS.items()},'basin':(GEOM,'GET',196608),'stage4_tar':(STAGE,'HEAD',0)}
for h in (24,48):
    u=S3+f'{NAME}{h:02d}.grib2'
    JOBS[f'f{h}_obj']=(u,'HEAD',0)
    JOBS[f'f{h}_idx']=(u+'.idx','GET',100000)

def token(h,b,length):
    rows=[l.split(':') for l in b.decode('ascii').splitlines() if l]
    labels={f'0-{h} hour acc fcst',f'0-{h//24} day acc fcst'}
    hits=[i for i,r in enumerate(rows) if len(r)>5 and r[2:5]==['d=2024070912','APCP','surface'] and r[5] in labels]
    if len(hits)!=1:
        raise ValueError('cumulative APCP not unique')
    i,=hits
    start,end=int(rows[i][1]),int(rows[i+1][1])
    if not 0<=start<end<=length or end-start>5_000_000:
        raise ValueError('nonfinite or unexpected GRIB range')
    return {'record':rows[i][0],'label':rows[i][5],'start':start,'end_inclusive':end-1}

def ring_area(ring):
    if ring[0]!=ring[-1] or len(ring)<4:
        raise ValueError('invalid polygon ring')
    return 6371008.8**2/2 * sum(math.radians(b[0]-a[0])*(math.sin(math.radians(a[1]))+math.sin(math.radians(b[1]))) for a,b in zip(ring,ring[1:]))


def get(key):
    url,method,cap=JOBS[key]
    row={'id':key,'url':url,'method':method}
    try:
        with urlopen(Request(url,method=method,headers={'User-Agent':'thesis-rainfall-discharge-metadata/1'}),timeout=12) as resp:
            row['http']=resp.status
            if resp.status!=200 or resp.url!=url:
                raise ValueError('unexpected HTTP status or redirect')
            row.update({k.lower():v for k in ('ETag','Content-Length','Last-Modified','Accept-Ranges','x-amz-version-id') if (v:=resp.headers.get(k)) is not None})
            b=resp.read(cap+1) if method=='GET' else b''
            if len(b)>cap:
                raise ValueError('metadata cap exceeded')
        if method=='GET':
            row.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
            if key.endswith('_idx'):
                return row,b
            j=json.loads(b)
            if key=='monitoring-locations':
                known=('monitoring_location_name','monitoring_location_number','agency_code','drainage_area','drainage_area_unit_of_measure','hydrologic_unit_code')
                row.update(feature_id=j.get('id'),properties={k:v for k,v in j['properties'].items() if k in known},geometry=j.get('geometry'))
                if row['feature_id']!=SID or row['properties'].get('agency_code')!='USGS':
                    raise ValueError('unexpected gauge ID or agency')
            elif key=='time-series-metadata':
                if any(l.get('rel')=='next' for l in j.get('links',[])):
                    raise ValueError('paginated series metadata')
                known=('monitoring_location_id','time_series_id','parameter_code','parameter_name','statistic_id','primary','unit_of_measure','begin_utc','end_utc','computation_period_identifier','computation_identifier')
                row.update(series=[{'feature_id':feat.get('id'),**{k:v for k,v in feat['properties'].items() if k in known}} for feat in j['features']])
                if any(f.get('monitoring_location_id')!=SID or f.get('parameter_code')!='00060' for f in row['series']):
                    raise ValueError('unexpected time-series ID or parameter')
            else:
                feat,=j['features']
                g=feat['geometry']
                if g['type'] not in ('Polygon','MultiPolygon'):
                    raise ValueError('invalid basin geometry type')
                row.update(geometry_type=g['type'],feature_id=feat.get('id'),properties=feat.get('properties'))
                if g['type']=='Polygon':
                    area=abs(ring_area(g['coordinates'][0]))-sum(abs(ring_area(r)) for r in g['coordinates'][1:])
                    if not 0 < area < 1_000_000_000:
                        raise ValueError('invalid/implausible watershed polygon')
                    row['spherical_simplified_area_km2']=round(area/1e6,3)
        row['status']='metadata_retrieved'
    except (ValueError,OSError,KeyError) as e:
        row['status']='blocked'
        row['reason']=f'{type(e).__name__}: {e}'
    return row,None

def audit():
    if hashlib.sha256((D/'LOCK.md').read_bytes()).hexdigest()!=LOCK_SHA:
        raise ValueError('outcome-blind lock changed')
    with ThreadPoolExecutor(max_workers=6) as ex:
        found=dict(zip(JOBS,ex.map(get,JOBS)))
    for h in (24,48):
        row,b=found[f'f{h}_idx']
        obj,_=found[f'f{h}_obj']
        if b is not None:
            try:
                if obj.get('status')!='metadata_retrieved' or obj.get('accept-ranges')!='bytes' or not obj.get('etag'):
                    raise ValueError('forecast HEAD/ETag/range unverified')
                row['cumulative_surface_apcp']=token(h,b,int(obj['content-length']))
                stamp=parsedate_to_datetime(obj['last-modified']).isoformat()
                index_stamp=parsedate_to_datetime(row['last-modified']).isoformat()
                if not min(VX)<=stamp<=index_stamp<=max(VX):
                    raise ValueError('archive modification outside nominal-to-cutoff interval')
                row['status']='cycle_coherent_index_candidate'
            except (ValueError,KeyError,IndexError) as e:
                row['status']='blocked'
                row['reason']=f'{type(e).__name__}: {e}'
    return {'scope':'HEAD, text inventories and geometry/station metadata only; no measured or simulated outcome values.',
            'design_sha256':hashlib.sha256((D/'LOCK.md').read_bytes()).hexdigest(), 'rows':[row for row,_ in found.values()]}

if __name__=='__main__':
    print(json.dumps(audit(),indent=2,sort_keys=True))
