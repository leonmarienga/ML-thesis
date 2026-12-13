from urllib.request import urlopen
from urllib.parse import urlencode
import xml.etree.ElementTree as E
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
bucket='https://noaa-nos-ofs-pds.s3.amazonaws.com/'
prefixes=[f'tbofs/netcdf/202409/tbofs.t{cyc}z.20240926.stations' for cyc in ('00','06','12','18')]
prefixes+=['tbofs/netcdf/2024/09/26/','OFS_Grid_Datum/tbofs']
keys=['OFS_Grid_Datum/tbofs.romsgrid.nc','OFS_Grid_Datum/tbofs_vdatums.nc']
def listing(p):
    u=bucket+'?'+urlencode({'list-type':2,'prefix':p,'max-keys':100})
    with urlopen(u,timeout=35) as r: obj=E.fromstring(r.read())
    assert obj.findtext('{*}IsTruncated')=='false'
    return {'prefix':p,'keys':[{'key':c.findtext('{*}Key'),'modified':c.findtext('{*}LastModified')}
                      for c in obj.findall('{*}Contents')]}
def read(k):
    with urlopen(bucket+k,timeout=60) as r:
        raw=r.read(32000000)
        assert len(raw)<32000000 and raw.startswith((b'CDF',b'\x89HDF'))
        name=k.rsplit('/',1)[-1]
        Path(name).write_bytes(raw)
        return {'url':bucket+k,'local_name':name,'size':len(raw),'sha256':sha256(raw).hexdigest(),'last_modified':r.headers.get('Last-Modified')}
with ThreadPoolExecutor() as pool:
    index=list(pool.map(listing,prefixes)); data=list(pool.map(read,keys))
print(json.dumps({'index':index,'downloads':data},indent=2,sort_keys=True))
