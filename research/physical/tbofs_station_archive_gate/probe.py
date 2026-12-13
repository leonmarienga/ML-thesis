from urllib.request import urlopen,Request
from urllib.error import URLError,HTTPError
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import xml.etree.ElementTree as E
from datetime import datetime,timezone
import json

base='https://www.ncei.noaa.gov/thredds/'
roster=('20201111','20230829','20240926')
def catalog(day):
    p=day[:4]+'/'+day[4:6]
    with urlopen(base+'catalog/model-tbofs-files/'+p+'/catalog.xml',timeout=45) as res: data=res.read()
    t=E.fromstring(data)
    ds=[n for n in t.iter() if (n.get('name') or '').endswith('.nc')]
    return {'catalog_bytes':len(data),'catalog_sha256':sha256(data).hexdigest(),
        'day_exact_objects':sum(day in n.get('name') for n in ds),
        'most_recent_listed_day':max(''.join([c for c in n.get('name').split('.') if len(c)==8 and c.isdigit()]) for n in ds),
        'selected':[{'name':n.get('name'),'path':n.get('urlPath'),
          'modified':next(c.text for c in n if c.get('type')=='modified')}
          for n in ds if day in n.get('name') and 'stations.forecast' in n.get('name')
          and ('t00z' in n.get('name') or 't12z' in n.get('name'))]}
daycats=dict(zip(roster,ThreadPoolExecutor().map(catalog,roster)))
def retrieve(obj):
    url=base+'fileServer/'+obj['path']
    with urlopen(url,timeout=70) as res:
        payload=res.read(12500000)
        assert len(payload)<12500000
        check={**obj,'bytes':len(payload),'sha256':sha256(payload).hexdigest(),'http_last_modified':res.headers.get('Last-Modified')}
    assert payload.startswith((b'CDF',b'\x89HDF'))
    Path(obj['name']).write_bytes(payload)
    return check
sel=[x for v in daycats.values() for x in v['selected']]
actual=list(ThreadPoolExecutor(max_workers=4).map(retrieve,sel))
print(json.dumps({'catalogs':daycats,'downloads':actual},sort_keys=True,indent=2))
