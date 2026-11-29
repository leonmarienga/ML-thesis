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
BODY=re.compile(r'^(.*FORECAST/ADVISORY NUMBER[ \t]+([0-9]+)[^\n]*)\n[^\n]*\b(AL\d{6})[ \t]*\n(?:ISSUED BY THE NWS WEATHER PREDICTION CENTER COLLEGE PARK MD[ \t]*\n)?(\d{4}) UTC [A-Z]{3} ([A-Z]{3}) (\d{1,2}) (\d{4})\b',re.M)
WMO=re.compile(r'^WTNT\d{2} (KNHC|KWNH) (\d{6})(?: (\w{3}))?\s*$',re.M)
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
        wd,corr,issuer=None,None,None
        if wh:
            issuer,code,corr=wh[-1].groups()
            dd,hh,mm=map(int,(code[:2],code[2:4],code[4:]))
            cand=[(day+H(days=k)).replace(hour=hh,minute=mm) for k in (-1,0,1) if (day+H(days=k)).day==dd]
            if len(cand)==1:wd=cand[0]
        body=' '.join(s[m.start():tail.end()].split())
        correction=bool(corr or re.search(r'\bCORRECT(ED|ION)?\b',m[1]) or re.search(r'\b(?:KNHC|KWNH)\s+DDHHMM\s+CC[A-Z]\b',h))
        found.append({'storm':m[3],'number':int(m[2]),'nominal':day,'wmo':wd,'corrected':correction,'issuer':issuer,'body_sha256':dg(body.encode())})
    return found

def safe(fn,*args):
    try:return fn(*args)
    except Exception:return None

inputs=list(csv.DictReader(open('roster.csv')))
nom=[]
for r in inputs:
    i=r['storm_id']; name=r['event']
    b=read(f'{OFF}/archive/{i[-4:]}/{name.upper()}.shtml',i+'-index.html')
    lst=sorted({(D.strptime(y+h,'%Y%m%d%H%M').replace(tzinfo=UTC),path,int(n))
        for y,h,path,n in LINK.findall(b.decode())
        if path.rsplit('/',1)[-1].split('.')[0].upper()==i})
    if len(lst)<2 or lst[-1][0]==lst[-2][0]:raise ValueError('missing or tied fixture nomination: '+i)
    for dt,path,n in lst[-2:]:
        nom.append((i,name,dt,path,n))
days=sorted({(dt+H(minutes=k)).date().isoformat() for _,_,dt,_,_ in nom for k in [-15,0,15]})
def listing(key):
    d,c=key
    q=urlencode({'cccc':c,'date':d})
    raw=read(IEM+'/nws/afos/list.json?'+q,f'{d}-{c}.json',3_000_000)
    return key,json.loads(raw)['data']
with ThreadPoolExecutor(4) as e:
    listings=dict(e.map(listing,[(d,c) for d in days for c in ('KNHC','KWNH')]))
jobs={}
for item in nom:
    i,name,dt,path,n=item
    keys={(dt+H(minutes=k)).date().isoformat() for k in (-15,0,15)}
    cands={}
    for day in sorted(keys):
        for src in ('KNHC','KWNH'):
            for r in listings[(day,src)]:
                m=re.fullmatch(r'\d{12}-(KNHC|KWNH)-WTNT\d{2}-TCMAT[1-5](?:-[A-Z]{3})?',r['product_id'])
                if m and m[1]==src and abs((tiso(r['entered'])-dt).total_seconds())<=900:
                    cands[r['product_id']]=r
    jobs[item]=cands
def text_body(pid):return pid,safe(read,IEM+'/nwstext/'+pid+'?nolimit=true',pid+'.txt',200000)
with ThreadPoolExecutor(4) as e:
    txt=dict(e.map(text_body,sorted({p for job in jobs.values() for p in job})))
rows=[]
for (i,name,dt,path,n),cs in jobs.items():
    why=[]; copies=[]; candidate_counts={}
    url=OFF+path
    b=safe(read,url,path.rsplit('/',1)[-1])
    os=([x for x in parse(b,True) if (x['storm'],x['number'],x['nominal'])==(i,n,dt)] if b else [])
    if len(os)!=1:
        why.append('no_unique_official_body')
    for pid,c in sorted(cs.items()):
        bb=txt[pid]
        q=parse(bb,False) if bb else []
        candidate_counts[pid]=[c['count'],len(q)]
        if not bb or len(q)!=c['count']:why.append('inventory_incomplete:'+pid)
        for x in q:
            if (x['storm'],x['number'],x['nominal'])==(i,n,dt):
                copies.append({**x,'id':pid,'iem_clock':c['entered'],'delegated':b'ISSUED BY THE NWS WEATHER PREDICTION CENTER COLLEGE PARK MD' in bb})
    equal=[x for x in copies if os and x['body_sha256']==os[0]['body_sha256']]
    if not equal:why.append('no_body_match')
    if any(x['corrected'] for x in os+copies) or len({x['body_sha256'] for x in copies})>1:
        why.append('correction_or_divergent_versions')
    if not any(x['wmo'] and x['issuer']==x['id'].split('-')[1] for x in equal):
        why.append('no_matching_issuer_clock')
    rows.append({'storm_id':i,'storm':name,'edition':n,'nominal':dt,'url':url,
        'official_source_sha256':dg(b) if b else None,'match':not why,
        'reasons':why,'candidates':candidate_counts,'matching_identity_rows':copies})
O.write_text(json.dumps(rows,indent=2,sort_keys=True,default=sf)+'\n')
