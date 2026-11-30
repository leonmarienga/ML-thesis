"""Map fixed event roster to exact NOAA v3 gage, reach, and Zarr chunk coordinates."""
import csv
from datetime import datetime,timedelta,timezone
import hashlib
import json
import numpy as np
from pathlib import Path
import sys
import zstandard

root=Path(sys.argv[1])
out=Path(sys.argv[2])
roster=Path('roster.csv')
metadata=json.loads((root/'nwm-zmetadata.json').read_bytes())['metadata']
d=zstandard.ZstdDecompressor()
def coord(k):
    m=metadata[f'{k}/.zarray'];dt=np.dtype(m['dtype']);n=m['shape'][0]
    a=np.frombuffer(d.decompress((root/f'nwm-{k}.zst').read_bytes(),max_output_size=dt.itemsize*n),dtype=dt)
    if len(a)!=n or m['chunks']!=[n]:raise ValueError('Unexpected archive layout')
    return a
g=np.char.strip(np.char.strip(coord('gage_id'),b'\x00'))
f=coord('feature_id')
shape=metadata['streamflow/.zarray']['chunks']
origin=datetime.fromisoformat(metadata['time/.zattrs']['units'].split(' since ')[1]).replace(tzinfo=timezone.utc)
h=timedelta(hours=1)
res={}
with roster.open(newline='') as fh:
    for r in csv.DictReader(fh):
        sites=np.flatnonzero(g==r['gauge'].encode())
        q={**r,'archive_matches': [{'index':int(i),'reach_id':int(f[i]),'feature_chunk':int(i)//shape[1]} for i in sites]}
        date=lambda k:datetime.fromisoformat(r[k])
        start=date('score_start_utc');end=date('score_end_exclusive_utc')
        if end-start!=288*h:raise ValueError('Roster scope')
        q['time_chunks']=list(range(((start-origin)//h)//shape[0],(((end-h-origin)//h)//shape[0])+1))
        q['current_nwps_crosscheck']=None
        p=Path('nwps')/(r['gauge']+'.json')
        if p.is_file():
            x=json.loads(p.read_bytes())
            q['current_nwps_crosscheck']={"lid":x['lid'],"reach_id":x['reachId'],"usgs_id":x['usgsId'],
               "agrees":len(sites)==1 and x['usgsId']==r['gauge'] and str(x['reachId'])==str(f[sites[0]]),
               "sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
        res[r['episode']]=q
if len(res)!=4:raise ValueError('Roster must have four episodes')
out.write_text(json.dumps(res,indent=2,sort_keys=True)+"\n")
