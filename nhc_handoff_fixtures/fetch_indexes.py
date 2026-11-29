from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv,urllib.request
ROOT=Path('acquired')
NHC='https://prod-west-nhc.woc.noaa.gov'
rows={r['event']:r['storm_id'] for r in csv.DictReader(open('roster.csv'))}
def get(x):
 name,i=x
 u=f'{NHC}/archive/{i[-4:]}/{name.upper()}.shtml'
 f=ROOT/(i+'-index.html')
 try:
  b=urllib.request.urlopen(u,timeout=12).read(1_500_001)
  if len(b)>1_500_000:raise ValueError('index cap')
  f.write_bytes(b)
  return name,i,u,len(b)
 except Exception as e:return name,i,u,type(e).__name__,str(e)
with ThreadPoolExecutor(4) as e:
 for r in e.map(get,rows.items()):print(*r)
