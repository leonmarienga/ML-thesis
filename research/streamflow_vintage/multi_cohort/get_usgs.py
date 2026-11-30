"""Bounded USGS continuous archive receipt acquisition, one request per locked gage."""
from pathlib import Path
import csv
from datetime import datetime, timedelta
import hashlib
import subprocess
from urllib.parse import urlencode

dest=Path('raw/usgs')
dest.mkdir(parents=True,exist_ok=True)
base='https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?'
with Path('roster.csv').open(newline='') as f:
    for r in csv.DictReader(f):
        g=r['gauge']; p=dest/(g+'.json')
        if p.is_file():
            print(g,"retained",hashlib.sha256(p.read_bytes()).hexdigest());continue
        start=(datetime.fromisoformat(r['score_start_utc'])-timedelta(days=1)).isoformat()
        end=(datetime.fromisoformat(r['score_end_exclusive_utc'])-timedelta(seconds=1)).isoformat()
        u=base+urlencode(dict(monitoring_location_id='USGS-'+g,parameter_code='00060',datetime=start+'/'+end,limit=2500,f='json'))
        tmp=p.with_suffix('.partial')
        result=subprocess.run(['curl','--fail','--silent','--show-error','--max-time','25','--max-filesize','6000000','-D',str(p.with_suffix('.headers')),u,'-o',str(tmp)],capture_output=True)
        if result.returncode:print(g,"not retrieved",result.returncode,result.stderr.decode().strip());continue
        tmp.rename(p);print(g,"retrieved",hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
