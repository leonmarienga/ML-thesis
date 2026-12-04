"""Reproduce metadata/no-score audit of two exact NOAA NDFD archived objects."""
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
from subprocess import check_output
import sys
from xml.etree import ElementTree as ET

P=Path(__file__).resolve().parent
O=Path(sys.argv[1])
def u(x): return int.from_bytes(x,'big')
def stamp(x): return datetime.fromisoformat(x.replace('Z','+00:00'))
def instant(x): return x.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def raw_headers(r):
    found=[]
    i=r.find(b'GRIB')
    while i>=0:
        assert tuple(r[i+6:i+8])==(0,2)
        end=i+u(r[i+8:i+16])
        assert end<=len(r) and r[end-4:end]==b'7777'
        sections={}
        j=i+16
        while j<end-4:
            n,u_id=u(r[j:j+4]),r[j+4]
            assert 5<=n<=end-j-4 and u_id not in sections
            sections[u_id]=r[j:j+n]
            j+=n
        assert j==end-4
        a,b,c=[sections[z] for z in (1,3,4)]
        assert a[11]==1 and (a[19],a[20])==(1,1)  # reference significance, production, type
        ref=datetime(u(a[12:14]),*a[14:19],tzinfo=timezone.utc)
        assert u(b[12:14])==10 and u(b[6:10])==37249
        assert u(c[7:9])==0 and tuple(c[9:11])==(2,22) and c[17]==1
        assert c[22]==103 and (c[23],u(c[24:28]))==(0,10)
        found.append((ref,u(c[18:22])))
        i=r.find(b'GRIB',end)
    return found

out=[]
for case in json.loads((P/'SOURCES.json').read_text()):
    date=case['date']; name=case['key'].rsplit('/',1)[1]; year=date[:4]
    xml=gzip.decompress((P/(date+'.xml.gz')).read_bytes())
    assert sha256(xml).hexdigest()==case['inventory_sha256']
    root=ET.fromstring(xml)
    assert root.findtext('{*}IsTruncated')=='false'
    ca=datetime.fromisoformat(date+'T'+case['hour_cutoff']+'+00:00')
    all_records=root.findall('{*}Contents')
    matched=[(stamp(e.findtext('{*}LastModified')),e.findtext('{*}Key'),int(e.findtext('{*}Size')))
             for e in all_records if e.findtext('{*}Key').rsplit('/',1)[-1].startswith('YWTZ98_KWBN_')]
    eligible=[x for x in matched if x[0]<=ca]
    last,key,size=max(eligible)
    assert key==case['key'] and last==stamp(case['archive_object_last_modified'])
    f=P/(name+'.bin')
    data=f.read_bytes()
    assert sha256(data).hexdigest()==case['object_sha256'] and len(data)==size
    h=raw_headers(data)
    assert h==[(ca,n) for n in range(3,70,3)]
    valid=[x+timedelta(hours=n) for x,n in h]
    gdal=json.loads(check_output(['gdalinfo','-json',str(f)]))
    assert gdal['size']==[193,193] and gdal['geoTransform'][1:6]==[2500.0,0.0,gdal['geoTransform'][3],0.0,-2500.0]
    assert len(gdal['bands'])==len(h)
    for band,(ref,lead),at in zip(gdal['bands'],h,valid,strict=True):
        m=band['metadata']['']
        assert m['GRIB_ELEMENT']=='WindGust' and m['GRIB_UNIT']=='[m/s]' and m['GRIB_SHORT_NAME']=='10-HTGL'
        assert 'PROD_STATUS=1(Operational_test)' in m['GRIB_IDS']
        assert int(m['GRIB_REF_TIME'])==int(ref.timestamp())
        assert int(m['GRIB_VALID_TIME'])==int(at.timestamp()) and int(m['GRIB_FORECAST_SECONDS'])==lead*3600
    matches=ET.fromstring(check_output(['gdallocationinfo','-xml','-wgs84','-b','1',str(f),'144.8000','13.4833']))
    pixel,line=map(int,[matches.attrib['pixel'],matches.attrib['line']])
    assert (pixel,line)==(47,143)
    # Do not read or use the decoded forecast value field as a score.
    obs=(O/(year+'_gust.psv.gz')).read_bytes()
    assert sha256(obs).hexdigest()==case['observations_sha256']
    rr=list(csv.DictReader(io.StringIO(gzip.decompress(obs).decode()),delimiter='|'))
    numeric={stamp(r['DATE']+'Z'):Decimal(r['wind_gust']) for r in rr if r['wind_gust']}
    obspeak=max(numeric.values())
    observed_end=stamp(case['obs_end_exclusive']+'T00:00:00Z')
    comparable_window=[t for t in valid if stamp(date+'T00:00:00Z')<=t<observed_end]
    exact=sorted(numeric.keys()&set(comparable_window))
    out.append(dict(episode=case['episode'],grib_messages=len(h),archive_rows=len(all_records),
                    same_header_candidates=len(matched),cutoff_candidates=len(eligible),
                    first_valid_utc=instant(valid[0]),last_valid_utc=instant(valid[-1]),
                    key=key,archive_object_last_modified=case['archive_object_last_modified'],
                    nominal_cycle_utc=instant(ca),production_status=1,site_pixel_line=[pixel,line],
                    valid_times_inside_observed_end_date=len(comparable_window),
                    exact_numeric_utc_matches=list(map(instant,exact)),
                    archived_gust_max_times_utc=[instant(t) for t,v in numeric.items() if v==obspeak],
                    timing_score_admitted=False,scientific_score_count=0))
print(json.dumps(out,sort_keys=True,indent=2))
