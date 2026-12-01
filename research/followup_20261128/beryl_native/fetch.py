"""Bounded public archive acquisition; approved quality flags only for flow."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from decimal import Decimal, InvalidOperation
import json, sys, tarfile, io
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode

LOCK='167e44874c9f7ed6f4c9f64af1ac99372f763981b783944a254d5694c7bc86f4'
ROOT='https://noaa-hrrr-bdp-pds.s3.amazonaws.com/hrrr.20240709/conus/'
STAGE='ncep_stage_iv_source_files_20240711'
TS='b9f52a99f7c9438295ba5bc567e7b1d2'
Q='https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?'+urlencode({
    'time_series_id':TS,'datetime':'2024-07-09T12:00:00Z/2024-07-12T12:00:00Z',
    'skipGeometry':'true','limit':600,'f':'json'})
R={24:(61294455,62408727,157765273,'00098304a9eec50852b34f80d0598bf6'),
   48:(63536829,65074223,160635588,'5a6337942d72dd2a17251c78ff6301d2')}

def require(x,s):
    if not x: raise ValueError(s)

def get(u,cap,etag=None,rng=None):
    req=Request(u,headers={'User-Agent':'thesis-archive-admission/1',
                           'Accept-Encoding':'identity'})
    if etag: req.add_header('If-Match',etag)
    if rng: req.add_header('Range','bytes='+rng.split('/')[0])
    with urlopen(req,timeout=20) as r:
        require(r.url==u and r.status==(206 if rng else 200),'response URL or HTTP status changed')
        if etag: require(r.headers.get('ETag')==etag,'ETag does not match the locked object')
        if rng: require(r.headers.get('Content-Range')=='bytes '+rng,'response Content-Range mismatch')
        b=r.read(cap+1)
        require(0<len(b)<=cap and (not etag or len(b)==cap),'object byte count mismatch')
        return b,dict(url=u,status=r.status,etag=r.headers.get('ETag'),
                      last_modified=r.headers.get('Last-Modified'),range=r.headers.get('Content-Range'),
                      retrieved_bytes=len(b),sha256=sha256(b).hexdigest())

def job(out,k):
    try:
        if k=='q':
            b,rec=get(Q,600000)
            j=json.loads(b)
            require(not any(i.get('rel')=='next' for i in j['links']),'pagination not supported')
            fields=('time','time_series_id','monitoring_location_id','parameter_code','approval_status','qualifier','unit_of_measure')
            rows=[]
            for f in j['features']:
                p=f['properties']
                row={k:p[k] for k in fields if k in p}
                try:
                    row['value_present']=Decimal(str(p.get('value'))).is_finite()
                except InvalidOperation:
                    row['value_present']=False
                rows.append(row)
            (out/'flow-flags.json').write_text(json.dumps(rows,sort_keys=True,indent=2)+'\n')
            rec['fields']=sorted(set().union(*(r.keys() for r in rows)))
        elif k=='stage':
            b,rec=get('https://water.noaa.gov/resources/downloads/precip/stageIV/2024/07/11/'+STAGE+'.tar',962560,'"eb000-61d854827ed79"')
            with tarfile.open(fileobj=io.BytesIO(b),mode='r:') as tf:
                mems=[m for m in tf.getmembers() if m.name==STAGE+'/conus_20240711_24h.grb2']
                require(len(mems)==1 and mems[0].isfile() and 0<mems[0].size<=len(b),'exact native member missing')
                rec['member']=mems[0].name
                b=tf.extractfile(mems[0]).read()
            (out/'stage.grb2').write_bytes(b)
        else:
            a,z,total,tag=R[int(k[1:])]
            b,rec=get(ROOT+'hrrr.t12z.wrfsfc'+k+'.grib2',z-a+1,'"'+tag+'"',f'{a}-{z}/{total}')
            (out/(k+'.grb2')).write_bytes(b)
        return k,rec
    except (ValueError, OSError, KeyError, tarfile.TarError) as e:
        return k,{'failure':type(e).__name__+': '+str(e)}

def main():
    require(sha256(Path(__file__).with_name('PROTOCOL.md').read_bytes()).hexdigest()==LOCK,'protocol changed')
    out=Path(sys.argv[1])
    out.mkdir()
    with ThreadPoolExecutor(max_workers=4) as ex:
        jobs=dict(ex.map(lambda k:job(out,k), ('f24','f48','stage','q')))
    print(json.dumps(jobs,sort_keys=True,indent=2))
    return int(any('failure' in j for j in jobs.values()))

if __name__=='__main__': sys.exit(main())
