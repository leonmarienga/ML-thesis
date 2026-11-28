"""Source feasibility only: match archived TCM editions and distinguish issue clocks."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime as D,timedelta as H,timezone as Z
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from hashlib import sha256
import csv,html,json,re,sys

A=Path(sys.argv[1]); A.mkdir(exist_ok=True)
O=Path(sys.argv[2])
OFF='https://prod-west-nhc.woc.noaa.gov'
IEM='https://mesonet.agron.iastate.edu/api/1'
ONLINE='--acquire' in sys.argv[3:]
UTC=Z.utc
BODY=re.compile(r'^(.*FORECAST/ADVISORY NUMBER[ \t]+([0-9]+)[^\n]*)\n[^\n]*\b(AL\d{6})\s*\n(\d{4}) UTC [A-Z]{3} ([A-Z]{3}) (\d{1,2}) (\d{4})\b',re.M)
WMO=re.compile(r'^WTNT\d{2} KNHC (\d{6})(?: (\w{3}))?\s*$',re.M)
LINK=re.compile(r'<!--\s*(\d{8})\s+(\d{4})\s*-->\s*<a href="([^"?]*?\.fstadv\.(\d+)\.shtml)(?:\?[^"]*)?"',re.I)
TAIL=re.compile(r'^\$\$\s*\n+FORECASTER[^\n]*',re.M)

def dg(b):return sha256(b).hexdigest()
def tiso(s):return D.fromisoformat(s.replace('Z','+00:00'))
def sf(d):return d.isoformat().replace('+00:00','Z')
def read(url,name,limit=2_000_000):
    p=A/name
    if p.exists():return p.read_bytes()
    if not ONLINE:raise FileNotFoundError(name)
    with urlopen(url,timeout=18) as f:
        b=f.read(limit+1)
    if not b or len(b)>limit:raise ValueError('size cap')
    q=p.with_suffix('.part')
    q.write_bytes(b);q.replace(p)
    return b

def parse(b,is_nhc):
    s=b.decode('utf-8',errors='strict').replace('\r','')
    if is_nhc:
        pres=re.findall(r'<pre\b[^>]*>(.*?)</pre>',s,re.S|re.I)
        s=html.unescape(next((x for x in pres if 'FORECAST/ADVISORY NUMBER' in x),''))
    # WMO clock is a separate observation; the official Web copy often has placeholders.
    found=[]
    for m in BODY.finditer(s):
        tail=TAIL.search(s,m.end())
        if not tail:continue
        h=s[max(0,m.start()-140):m.start()]
        wh=list(WMO.finditer(h))
        day=D.strptime(f'{m[7]} {m[5]} {m[6]} {m[4]}','%Y %b %d %H%M').replace(tzinfo=UTC)
        wd,corr=None,None
        if wh:
            code,corr=wh[-1].groups()
            dd,hh,mm=map(int,(code[:2],code[2:4],code[4:]))
            cand=[(day+H(days=k)).replace(hour=hh,minute=mm) for k in (-1,0,1) if (day+H(days=k)).day==dd]
            if len(cand)==1:wd=cand[0]
        body=' '.join(s[m.start():tail.end()].split())
        correction=bool(corr or re.search(r'\bCORRECT(ED|ION)?\b',m[1]) or re.search(r'\bKNHC\s+DDHHMM\s+CC[A-Z]\b',h))
        found.append({'storm':m[3],'number':int(m[2]),'nominal':day,'wmo':wd,'corrected':correction,'body_sha256':dg(body.encode())})
    return found

def safe(fn,*args):
    try:return fn(*args)
    except Exception:return None

R=list(csv.DictReader(open('roster.csv')))
events={a['storm_id']:a['event'] for a in R}
assert len(R)==39 and len(events)==13
indexes={}
for storm,name in events.items():
    raw=safe(read,f'{OFF}/archive/{storm[-4:]}/{name.upper()}.shtml',storm+'-index.html')
    pairs=[]
    if raw is not None:
        for ds,h,path,n in LINK.findall(raw.decode(errors='replace')):
            if path.rsplit('/',1)[-1].split('.')[0].upper()!=storm:continue
            pairs.append((D.strptime(ds+h,'%Y%m%d%H%M').replace(tzinfo=UTC),path,int(n)))
    indexes[storm]=(dg(raw) if raw is not None else None,sorted(set(pairs)))
nominated=[]
for row in R:
    cut=tiso(row['cutoff']); checksum,index=indexes[row['storm_id']]
    row['index_sha256']=checksum
    valid=[p for p in index if cut-H(hours=12)<=p[0]<=cut]
    if not valid:
        row['status']='index_missing_or_unparsed' if not index else 'no_index_nomination_within_12h';continue
    t,path,n=valid[-1]
    if len({v for v in valid if v[0]==t})!=1:
        row['status']='ambiguous_index_nomination';continue
    row.update(index_nominal=sf(t),nhc_url=OFF+path,advisory_number=n)
    nominated.append(row)
# Also test the known early Dorian correction, not part of the 39 rows.
stress={'event':'Dorian known correction','storm_id':'AL052019','advisory_number':17,'index_nominal':'2019-08-28T15:00:00Z',
        'cutoff':'2019-08-28T15:30:00Z','nhc_url':OFF+'/archive/2019/al05/al052019.fstadv.017.shtml'}
nominated.append(stress)
days=sorted({(tiso(r['index_nominal'])+H(minutes=k)).date().isoformat() for r in nominated for k in (-15,0,15)})
def daily(d):
    b=safe(read,IEM+'/nws/afos/list.json?'+urlencode({'cccc':'KNHC','date':d}),'i-'+d+'.json',3_000_000)
    return d,(dg(b),json.loads(b)['data']) if b else (None,[])
def fetch_nhc(r):
    return r['nhc_url'],safe(read,r['nhc_url'],r['nhc_url'].rsplit('/',1)[-1])
with ThreadPoolExecutor(5) as ex:
    archive=dict(ex.map(daily,days))
    official=dict(ex.map(fetch_nhc,[dict(r) for r in {r['nhc_url']:r for r in nominated}.values()]))
def candidates(r):
    t=tiso(r['index_nominal'])
    ds={(t+H(minutes=k)).date().isoformat() for k in (-15,0,15)}
    ts=[]
    for d in sorted(ds):
        for x in archive[d][1]:
            if not re.fullmatch(r'\d{12}-KNHC-WTNT\d{2}-TCMAT[1-5](?:-[A-Z]{3})?',x['product_id']):continue
            if abs((tiso(x['entered'])-t).total_seconds())<=900:
                ts.append((x['product_id'],x['entered'],d,x['count']))
    return ts
cands={i for r in nominated for i,*_ in candidates(r)}
def retrieve(pid):
    return pid,safe(read,IEM+'/nwstext/'+pid+'?nolimit=true',pid+'.txt',150_000)
with ThreadPoolExecutor(5) as ex: fetched=dict(ex.map(retrieve,sorted(cands)))
for r in nominated:
    cut=tiso(r['cutoff']); nominal=tiso(r['index_nominal'])
    b=official[r['nhc_url']]; matched=set()
    r['nhc_sha256']=dg(b) if b else None
    o=parse(b,True) if b else []
    r['iem_candidates']=[]; choice=[]
    dset={(nominal+H(minutes=k)).date().isoformat() for k in (-15,0,15)}
    candidate_complete=all(archive[d][0] is not None for d in dset)
    for pid,entered,d,count in candidates(r):
        q=fetched[pid]
        r['iem_candidates'].append([pid,entered,archive[d][0],count,dg(q) if q else None])
        if not q:
            candidate_complete=False
            continue
        versions=parse(q,False)
        if len(versions)!=count:
            candidate_complete=False
        for z in versions:
            if (z['number'],z['storm'],z['nominal'])!=(r['advisory_number'],r['storm_id'],nominal):continue
            choice.append((z,pid,tiso(entered)))
            matched.add(z['body_sha256'])
    consistent=len(o)==1 and (o[0]['number'],o[0]['storm'],o[0]['nominal'])==(r['advisory_number'],r['storm_id'],nominal)
    r['iem_matches']=[{**x,'nominal':sf(x['nominal']),'wmo':sf(x['wmo']) if x['wmo'] else None,'id':i,'iem_clock':sf(t)} for x,i,t in choice]
    if b is None:r['status']='nhc_body_unavailable';continue
    if not consistent:r['status']='nhc_identity_or_schema_unresolved';continue
    p=o[0]; r['nhc_body_sha256']=p['body_sha256']
    if p['corrected'] or any(x['corrected'] for x,_,_ in choice) or len(matched)>1:
        r['status']='correction_or_divergent_versions';continue
    if not candidate_complete:r['status']='iem_candidate_inventory_incomplete';continue
    if not choice:r['status']='no_matching_iem_identity';continue
    reconciled=[(x,i,t) for x,i,t in choice if x['body_sha256']==p['body_sha256']]
    if not reconciled:r['status']='normalized_bulletin_differs';continue
    supported=[(x,i,t) for x,i,t in reconciled if x['wmo'] and abs((x['wmo']-nominal).total_seconds())<=900 and max(x['wmo'],nominal,t)<=cut]
    r['status']='documented_timing_supported' if supported else 'clock_unresolved_or_after_cutoff'
O.write_text(json.dumps({'cutoff_cases':R,'correction_stress':stress},indent=2,sort_keys=True)+'\n')
