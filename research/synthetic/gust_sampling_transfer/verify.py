"""Independently score the generated held trace from exact integer values."""
from pathlib import Path
import csv
import sqlite3
import json
from hashlib import sha256
P=Path(__file__).resolve().parent
assert sha256((P/'trace.tsv').read_bytes()).hexdigest() == (P/'TRACE_SHA256.txt').read_text().split()[0]
with sqlite3.connect(':memory:') as c:
    c.execute('create table d(id text,s text,k text,a text,n int,o int,truth int,p int,u int, primary key(id,k,a))')
    ds=list(csv.reader((P/'trace.tsv').open(),delimiter='\t'))
    assert ds.pop(0)==['episode','shape','clock','arm','samples','observed','latent','point','upper']
    c.executemany('insert into d values(?,?,?,?,?,?,?,?,?)',[(*r[:-1],r[-1] or None) for r in ds])
    assert len(ds)==7200
    assert c.execute('select count(distinct id) from d').fetchone()==(600,)
    assert c.execute("select count(*) from d where substr(id,1,5)!='held:' or n<2 or o>truth or p<o or (u is not null and u<p)").fetchone()==(0,)
    assert c.execute("select count(*) from (select id from d group by id having min(truth)!=max(truth) or count(*)!=12)").fetchone()==(0,)
    assert c.execute("select count(*) from d where (a='max' and p!=o) or (a in ('max','broad-pooled'))!=(u is null)").fetchone()==(0,)
    assert c.execute("""select count(*) from d r join d s on r.id=s.id and r.a=s.a
        where r.k='routine' and ((s.k='special' and s.o<r.o) or (s.k='blackout' and s.o>r.o))""").fetchone()==(0,)
    sql=c.execute('select s,k,a,count(*),sum(abs(p-truth)),sum(p-truth),sum(u>=truth) from d group by s,k,a order by s,k,a').fetchall()
    keys='shape clock arm n abs_error_tenths signed_error_tenths upper_count'.split()
    expected=[dict(zip(keys,r)) for r in sql]
    assert json.loads((P/'RESULT.json').read_text())==expected and len(expected)==24
print('PASS: 600 held episodes, 7,200 scores, 24 aggregate cells, clock ordering and held-namespace membership')
