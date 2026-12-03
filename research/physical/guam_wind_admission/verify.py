"""Verify event window coverage, preserved source flags and published wind summaries."""
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from subprocess import check_output
from datetime import datetime
from pathlib import Path
import csv
import gzip
import io
import json
import sqlite3

P=Path(__file__).resolve().parent
PARAMS=[
 ('2023','2023-05-24','2023-05-26',159,146,'46.8','46.8','2023-05-24T09:54:00','FM15',91,
  {'5':134,'1':9,'2':3},{'343':134,'223':12},'PSHGUM_2023WP02_Mawar_Summary.pdf','ceac772d984c31478273b6f160699258957a4cfaabbf63ff45b08032fffee389'),
 ('2026','2026-04-13','2026-04-16',234,210,'39.1','37.6','2026-04-14T05:44:00','FM16',76,
  {'':210},{'413':210},'PSHGUM_2026WP04_Sinlaku_Summary.pdf','d3b7e7ee50b25ab3d1e3b0913916f33b08475e9a681023fbd10c062f1e5b4a59'),
]
result=[]
for year,a,b,n,m,maximum,routine,t,typ,kt,quals,sources,pdf,dig in PARAMS:
    rows=list(csv.DictReader(io.StringIO(gzip.decompress((P/(year+'_gust.psv.gz')).read_bytes()).decode()),delimiter='|'))
    counts=Counter()
    assert len(rows)==n and len({r['DATE'] for r in rows})==n
    amounts=[]
    for row in rows:
        assert tuple(row[x] for x in ('STATION','Station_name','LATITUDE','LONGITUDE','ELEVATION'))==('GQW00041415','GUAM INTL AP','13.4833','144.8','77.4')
        d=datetime.fromisoformat(row['DATE'])
        assert a<=d.date().isoformat()<b
        if row['wind_gust']!='':
            amounts.append((row['DATE'],Decimal(row['wind_gust']),row['wind_gust_Report_Type'],row['wind_gust_Quality_Code'],row['wind_gust_Source_Code']))
        counts[d.date().isoformat()]+=1
    assert len(amounts)==m
    assert Counter(row[3] for row in amounts)==quals
    assert Counter(row[4] for row in amounts)==sources
    assert all(z[1].is_finite() and z[1]>=0 for z in amounts)
    # Separate SQL ordering on integer tenths, no import from extraction module.
    with sqlite3.connect(':memory:') as c:
        c.execute('create table gust(t text, val int, typ text)')
        c.executemany('insert into gust values(?,?,?)',[(k,int(v*10),typ) for k,v,typ,_,_ in amounts])
        assert c.execute('select t,val,typ from gust order by val desc,t limit 1').fetchone()==(t,int(Decimal(maximum)*10),typ)
        assert c.execute("select max(val) from gust where typ='FM15'").fetchone()==(int(Decimal(routine)*10),)
    knots=(Decimal(maximum)*Decimal(3600)/Decimal(1852)).quantize(Decimal(1),rounding=ROUND_HALF_UP)
    assert knots==kt
    if (P/pdf).is_file():
        assert sha256((P/pdf).read_bytes()).hexdigest()==dig
        text=check_output(['pdftotext','-layout',str(P/pdf),'-'],text=True)
        lines=[' '.join(x.split()) for x in text.splitlines() if 'Guam International Airport' in x and 'ASOS' in x]
        assert ('Guam International Airport GU ASOS 62 91' if year=='2023' else 'Guam International Airport GU ASOS 76') in lines
    result.append(dict(year=year,unique_times=n,gusts=m,quality=quals,source=sources,
                       gust_peak_m_s=maximum,routine_only_peak_m_s=routine,
                       gust_peak_time_utc=t,report_type=typ,rounded_knots=kt))
print(json.dumps(result,indent=2,sort_keys=True))
