"""Development years only. Check whether zero-row cumulative area reproduces the future restart."""
import zipfile,csv,io,collections,sys,json,hashlib
from pathlib import Path
root,spec=map(Path,sys.argv[1:])
identities=json.loads(spec.read_text())
result={}
for y in ('2018','2019'):
 p=identities[y]; b=root/p['name']
 assert hashlib.sha256(b.read_bytes()).hexdigest()==p['sha256']
 with zipfile.ZipFile(b) as z,z.open(z.namelist()[0]) as fd:
  raw=collections.defaultdict(dict)
  for r in csv.DictReader(io.TextIOWrapper(fd,encoding='utf-8-sig')):
   k=(r['ID'],int(r['DOB'])); assert k[1] not in raw[k[0]]
   raw[k[0]][k[1]]=tuple(float(r[f]) for f in ('firearea','cumuarea','prevgrow'))
 c=collections.Counter()
 for d in raw.values():
  prevpos=None; zer=[]; prev=None
  for t,v in sorted(d.items()):
   g,A,b=v
   if g>0:
    if zer and prevpos and prev and t-prev[0]==1:
     c['restart_with_previous_positive']+=1
     c['all_zero_rows_equal_subsequent_restart_cumulative']+=all(abs(A-x[1])<=.01 for _,x in zer)
     c['previous_growth_field_equals_prior_positive']+=abs(prevpos[1][0]-b)<=.01
     c['restart_cumulative_delta_from_prior_positive_matches_restart_increment']+=abs(A-prevpos[1][1]-g)<=.01
    prevpos=(t,v);zer=[]
   elif g==0:zer.append((t,v))
   prev=(t,v)
 result[y]=dict(c)
print(json.dumps(result,indent=2,sort_keys=True))
