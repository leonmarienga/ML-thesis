"""Reconstruct bounded archived wind support from pinned NOAA and IEM inputs."""
from collections import Counter
from datetime import datetime, timezone, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

from scipy.io import netcdf_file

ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
start=datetime(2021,8,29,12,tzinfo=timezone.utc)
stop=start+timedelta(hours=12)
def date(t): return datetime.fromtimestamp(int(t),timezone.utc).strftime('%Y-%m-%d %H:%M')
for line in Path(__file__).with_name('SOURCE_SHA256SUMS').read_text().splitlines():
    checksum,name=line.split('  ',1)
    if sha256((ROOT/name).read_bytes()).hexdigest()!=checksum:
        raise SystemExit('source digest mismatch: '+name)
def json_src(name): return json.loads((ROOT/name).read_text())
def stats(d):
    largest=max(d.values())
    return dict(n=len(d),first=min(d),last=max(d),max=largest,max_utc=[i for i in d if d[i]==largest])
def ids(s,name,keys,flag='0,0'):
    a=json_src(name)
    assert a['metadata']['id']==s
    rows={r['t']:r for r in a['data']}
    assert len(rows)==len(a['data'])
    assert rows.keys()<=grid
    good={k:{t:float(r[k]) for t,r in rows.items() if r['f']==flag and r[k]!=''} for k in keys}
    return rows,good,dict(meta=a['metadata'],rows=len(rows),flags=dict(sorted(Counter(r['f'] for r in rows.values()).items())),missing_time_rows=len(grid-rows.keys()),usable={k:stats(d) for k,d in good.items()})
grid={date((start+timedelta(minutes=6*i)).timestamp()) for i in range(120)}
data={}
tables={}
for s in ('8760721','8760922','8761724'):
    rows,data[s],tables[s]=ids(s,s+'.coops.json',('s','g'))
_,_,pressure=ids('8760922','pilot_pressure.json',('v',),flag='0,0,0')
assert 'No data was found' in json_src('pilot_later.json')['error']['message']
nc={}
for station,pair in (('burl1',None),('gisl1','8761724'),('pstl1','8760922')):
    with netcdf_file(ROOT/(station+'.nc'),mmap=False) as f:
        times=f.variables['time']
        assert times.units==b'seconds since 1970-01-01 00:00:00 UTC'
        indices=[(i,date(t)) for i,t in enumerate(times[:]) if start.timestamp()<=t<stop.timestamp()]
        assert len(indices)==len(set(t for i,t in indices))
        winds={}
        for key,code in (('wind_spd','s'),('gust','g')):
            variable=f.variables[key]
            assert variable.units==b'meters/second' and variable._FillValue==99
            d={t:round(float(variable[i,0,0]),1) for i,t in indices if variable[i,0,0]!=variable._FillValue}
            a=stats(d)
            if pair is not None:
                c=data[pair][code]
                overlap=c.keys()&d.keys()
                a['COOPS_comparison']=dict(exact=sum(d[t]==c[t] for t in overlap),overlap=len(overlap),COOPS_only=len(c.keys()-d.keys()),NDBC_only=len(d.keys()-c.keys()),max_difference=round(max(abs(d[t]-c[t]) for t in overlap),1))
            winds[code]=a
        nc[station]=dict(time_rows=len(indices),usable=winds)
updates={}
for key in ('1400','1600','1655'):
    text=(ROOT/f'tcu-{key}.txt').read_text()
    pattern=re.search(r'^WTNT64 KNHC 29(\d{4})$',text,re.M)
    assert pattern and 'AL092021' in text
    h=pattern.group(1)
    updates[key]=dict(header_utc=h,archive_key=key)
print(json.dumps(dict(window_utc=['2021-08-29 12:00','2021-08-30 00:00'],COOPS_wind=tables,COOPS_PSTL1_pressure=pressure,
                     COOPS_PSTL1_later_wind='no data response for Aug 30–31',NDBC_stdmet=nc,TCU=updates),indent=2,ensure_ascii=False))
