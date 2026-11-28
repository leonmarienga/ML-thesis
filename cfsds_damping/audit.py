"""Independent SQLite window reconstruction and scoring of locked model coefficients."""
from pathlib import Path
import csv, json, sys, sqlite3, io, math, hashlib
from zipfile import ZipFile
source, ids, results=map(Path,sys.argv[1:]); ids=json.loads(ids.read_text()); results=json.loads(results.read_text())
db=sqlite3.connect(':memory:')
db.execute('create table inputs (y integer, id text, t integer, day integer, area real, inc real)')
for y, spec in ids.items():
    p=source/spec["name"]
    assert p.stat().st_size==spec["bytes"] and hashlib.sha256(p.read_bytes()).hexdigest()==spec["sha256"]
    with ZipFile(p) as z:
        with z.open(z.namelist()[0]) as s:
            rows=csv.DictReader(io.TextIOWrapper(s,encoding='utf-8-sig',newline=''))
            def items():
                for row in rows:
                    assert row['year']==y and row['ID'].strip()
                    t=int(row['DOB'])
                    try:
                        d=int(row['fireday']); a=float(row['cumuarea']); g=float(row['firearea'])
                        ok=1<=t<=365+(int(y)%4==0) and d>0 and math.isfinite(a) and math.isfinite(g) and a>0 and g>=0
                    except ValueError:ok=False
                    yield (int(y),row['ID'].strip(),t,d if ok else None,a if ok else None,g if ok else None)
            db.executemany('insert into inputs values (?,?,?,?,?,?)',items())
db.executescript("""
create table cases as
with blocked as (
 select id from inputs group by id having min(y)!=max(y)
 union select id from inputs group by y,id,t having count(*)>1
), s as (
 select *,
 lag(t,2) over w t2,lag(t) over w t1,lag(day,2) over w d2,lag(day) over w d1,
 lag(area,2) over w a2,lag(area) over w a1,lag(inc) over w g1,lag(inc,2) over w g2
 from inputs where id not in (select id from blocked)
 window w as(partition by y,id order by t)
)
select y,id,day,inc, a1-a2 as g, sqrt(a1) as r,sqrt(a1)-sqrt(a2) as dr,
 case when d1<=7 then 0 when d1<=21 then 1 else 2 end as age
from s where t-t1=1 and t-t2=2 and day-d1=1 and day-d2=2
 and a1>=a2 and area>=a1 and abs(area-a1-inc)<=.01 and abs(a1-a2-g1)<=.01 and g2 is not null;
""")
for y,fires,days in db.execute("select y,count(distinct id),count(*) from cases group by y order by y"):
    assert (fires,days)==(results['coverage'][str(y)]['fires'],results['coverage'][str(y)]['days'])
for m in results['scores']['2020']['risks']:
    Q=results['q'].get(m,[1.]*3)
    expr={"zero":"0", "persistence":"g", "scale":"q*g"}.get(m,"2*r*q*dr+q*q*dr*dr")
    sql=f"""with p as (
    select y,id,inc,{expr} as pred from (select *,case age when 0 then ? when 1 then ? else ? end q from cases where y>=2018)
    ), by_fire as (select y,id,avg(abs(inc-pred)) as err from p group by y,id)
    select y,avg(err) from by_fire group by y"""
    for y,value in db.execute(sql,Q):
        exp=results['scores'][str(y)]['risks'][m]['equal_fire_mae_ha']
        assert math.isclose(value,exp,abs_tol=1e-9), (y,m,value,exp)
for j,a in enumerate(results['fit_audit']):
    # Algebraically independent SQL calibration curve with exact analytic prior grid.
    s="""with p as (select id,inc,?*g parea, 2*r*?*dr+(?*dr)*(?*dr) prad,r,dr
    from cases where y<2018 and age=?), per_fire as (
      select id,avg(abs(parea-inc)) area,avg(abs(prad-inc)) rad from p group by id
    ) select avg(area),avg(rad) from per_fire"""
    prior=" union all ".join("select %.17g q"%([.55,.35,.15][j]+.4*(i+.5)/11) for i in range(11))
    h=f"""with prior as ({prior}), n as (select id,count(*) c from cases where y<2018 and age=? group by id)
    select sum(abs((?*dr)*(2*r+?*dr) -(q*dr)*(2*r+q*dr))/n.c)/11/(select count(*) from n)
      from cases join n using (id) cross join prior where y<2018 and age=?"""
    for i in range(21):
        q=i/20
        obs=db.execute(s,(q,q,q,q,j)).fetchone()
        syn=db.execute(h,(j,q,q,j)).fetchone()[0]
        for m,v in zip(('scale','radial_real','radial_hybrid'),(*obs,.75*obs[1]+.25*syn)):
            assert math.isclose(v,a["losses"][m][i],abs_tol=1e-8), (j,m,i,v,a["losses"][m][i])
print("Exact annual cohorts; matched all 30 archive score cells and 189 calibration loss cells (SQLite).")
