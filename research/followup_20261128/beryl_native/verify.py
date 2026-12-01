"""Check exact locked windows, GRIB identities and value-free discharge flags."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from collections import Counter
import json, sys, subprocess
from pathlib import Path

def require(x,s):
    if not x: raise ValueError(s)

def num(b): return int.from_bytes(b,'big')

UTC=timezone.utc
T=[datetime(2024,7,i,12,tzinfo=UTC) for i in (9,10,11,12)]
HOUR=timedelta(hours=1)
S='b9f52a99f7c9438295ba5bc567e7b1d2'
H={'f24':'c0c8ef31ec16544ff5f453068a10796d859d6c3bd37861ec77ed380afe7a3446',
   'f48':'6b3dac5ba6de6dd562338a9fdca73d08cc1edc8cc247f4abaf066ba93150e816',
   'stage':'413f946b3f54a5bf9fbecc51de37e4f8cda1cabb19d8fd45596d0d34ebb4f457'}

def stamp(b): return datetime(num(b[:2]),*b[2:7],tzinfo=UTC)

def parse(b):
    require(b[:4]==b'GRIB' and b[6:8]==bytes([0,2]) and num(b[8:16])==len(b)
            and b[-4:]==b'7777','not an exact single GRIB2 meteorological message')
    i,s=16,{}
    for tag in (1,3,4,5,6,7):
        n=num(b[i:i+4])
        require(5<=n<=len(b)-4-i and b[i+4]==tag,'wrong section layout')
        s[tag]=b[i:i+n]
        i+=n
    require(i==len(b)-4,'extra section or trailing bytes')
    ids,g,p=(s[j] for j in (1,3,4))
    require(len(ids)==21 and num(ids[5:7])==7 and ids[19]==0,'not NCEP operational')
    require(len(p)==58 and num(p[7:9])==8 and p[9:11]==bytes([1,8])
            and p[17]==1 and p[22:28]==bytes([1,0,0,0,0,0]) and p[28]==255
            and p[41]==1 and p[46:49]==bytes([1,2,1]),'not single hourly-range surface APCP')
    ref,end=stamp(ids[12:19]),stamp(p[34:41])
    a=ref+num(p[18:22])*HOUR
    h=num(p[49:53])
    require(a+h*HOUR==end,'duration does not close')
    return dict(reference=ref.isoformat(),start=a.isoformat(),end=end.isoformat(),duration=h,
                section3_sha256=sha256(g).hexdigest(),template=num(g[12:14]),
                section1_hex=ids.hex(),section4_hex=p.hex(),kind=ids[20],
                process=p[13],missing_count_field=num(p[42:46]))

def matched(d):
    a,b,c=(d[k] for k in ('f24','f48','stage'))
    for row,i,j,kind in [(a,0,1,1),(b,0,2,1),(c,1,2,0)]:
        require((row['reference'],row['start'],row['end'],row['kind'])==
                (T[i].isoformat(),T[i].isoformat(),T[j].isoformat(),kind),'wrong role, date or accumulation support')
    require(a['section3_sha256']==b['section3_sha256'] and a['process']==b['process'],
            'different forecast grid or process')
    require(a['missing_count_field']==b['missing_count_field']==0,'forecast statistical-input flag')
    return c['missing_count_field']==0

def gdal(path,row):
    d=json.loads(subprocess.check_output(['gdalinfo','-json',str(path)]))
    band,=d['bands']
    m=band['metadata']['']
    for k,val in {'UNIT':'[kg/(m^2)]','SHORT_NAME':'0-SFC','PDS_PDTN':'8',
                  'REF_TIME':str(int(datetime.fromisoformat(row['reference']).timestamp())),
                  'VALID_TIME':str(int(datetime.fromisoformat(row['end']).timestamp()))}.items():
        require(m['GRIB_'+k]==val,'GDAL discrepancy: '+k)
    return dict(size=d['size'],crs_sha256=sha256(d['coordinateSystem']['wkt'].encode()).hexdigest(),
                affine=d['geoTransform'])

def flow(rows):
    accepted={}
    for row in rows:
        require(set(row)=={'time','monitoring_location_id','time_series_id','parameter_code',
                'approval_status','qualifier','unit_of_measure','value_present'},'unexpected flow schema')
        require((row['monitoring_location_id'],row['time_series_id'],row['parameter_code'],
                 row['unit_of_measure'])==('USGS-04288000',S,'00060','ft^3/s'),'different discharge series')
        t=datetime.fromisoformat(row['time'])
        require(t.utcoffset()==timedelta(0) and t.second==t.microsecond==0 and T[0]<=t<=T[3]
                and t not in accepted,'duplicate, off-window or nonnative UTC timestamp')
        accepted[t]=row['approval_status']=='Approved' and row['qualifier'] is None and row['value_present'] is True
    right_excluded=accepted.pop(T[3],None) is not None
    hourkeys=[T[0]+i*HOUR for i in range(72)]
    missing=[t.isoformat() for t in hourkeys if t not in accepted]
    inadmissible=[t.isoformat() for t in hourkeys if t in accepted and not accepted[t]]
    return dict(native_rows=len(accepted),native_admissible=sum(accepted.values()),right_excluded=right_excluded,
                cadence_minutes=sorted(Counter((b-a)/timedelta(minutes=1) for a,b in zip(sorted(accepted),sorted(accepted)[1:])).items()),
                exact_hour_expected=len(hourkeys),exact_hour_approved=len(hourkeys)-len(missing)-len(inadmissible),
                exact_hour_missing=missing,exact_hour_inadmissible=inadmissible)

def main(p):
    rows={}
    for k,h in H.items():
        path=p/(k+'.grb2')
        b=path.read_bytes()
        require(sha256(b).hexdigest()==h,'pinned GRIB digest mismatch '+k)
        rows[k]=parse(b)
        rows[k]['gdal']=gdal(path,rows[k])
    clean=matched(rows)
    require(rows['f24']['gdal']==rows['f48']['gdal'],'GDAL forecast grids do not agree')
    return dict(grib_sha256=H,headers=rows,stage_zero_missing_count=clean,flow=flow(json.loads((p/'flow-flags.json').read_text())),
                gdal_version=subprocess.check_output(['gdalinfo','--version'],text=True).strip(),
                scope='Retrospective archive metadata and flow flags only; no numerical rainfall/discharge comparison, masks, values or verified public clock.')

if __name__=='__main__':
    print(json.dumps(main(Path(sys.argv[1])),sort_keys=True,indent=2))
