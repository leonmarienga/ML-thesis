"""Independent SQL verification; use archive order and a literal UTC timestamp join."""
import gzip
import json
import sqlite3
from pathlib import Path

D = Path(__file__).resolve().parent
for y in json.loads((D/'results.json').read_text()):
    with sqlite3.connect(':memory:') as c:
        for t, ext in [('fine','.json.gz'),('coarse','-6.json.gz')]:
            c.execute(f'create table {t}(k integer primary key, t text not null unique, v integer)')
            rows = json.loads(gzip.decompress((D/(y['day']+ext)).read_bytes()))['data']
            c.executemany(f'insert into {t}(t,v) values(?,?)', [(r['t'],round(1000*float(r['v'])) if r['v'] else None) for r in rows])
        for t, peak_name, count_name in [('fine','peak_one','one_minute_available'),('coarse','peak_six','verified_six_minute')]:
            v, tm = c.execute(f'select v,t from {t} order by v desc,t limit 1').fetchone()
            assert (v,tm) == (y[peak_name]['mm'],y[peak_name]['first_utc'])
            assert c.execute(f'select count(v) from {t}').fetchone()[0] == y[count_name]
        p = c.execute("select count(f.v),sum(f.v!=c.v),max(abs(f.v-c.v)) from fine f join coarse c on f.t=c.t where f.v is not null").fetchone()
        assert p == tuple(y[z] for z in ['matched','different','max_abs_difference_mm'])
        for i,row in enumerate(y['peak_by_one_minute_phase']):
            assert c.execute('select v,t from fine where (k-1)%6=? order by v desc,t limit 1',(i,)).fetchone() == (row['mm'],row['first_utc'])
        spans = c.execute("""select min(t),max(t) from
          (select k,t,k-row_number() over(order by k) as block from fine where v is null)
          group by block order by min(k)""").fetchall()
        assert [list(pair) for pair in spans] == y['missing_one_inclusive']
        assert dict(c.execute("select json_extract(value,'$.f'),count(*) from json_each(?) group by 1", (json.dumps(rows),))) == y['quality_flags_six']
        assert c.execute('select count(*)-count(v) from fine').fetchone()[0] + y['one_minute_available'] == 2880
print('PASS: both windows, both product counts/peaks, aligned differences, missing spans, flag counts and all 12 phase peaks')
