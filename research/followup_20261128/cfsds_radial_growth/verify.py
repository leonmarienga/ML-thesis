"""Independent SQLite aggregation and numerically stable radius identities."""
import csv,io,json,math,sqlite3,sys
from pathlib import Path
from zipfile import ZipFile

root, results = map(Path,sys.argv[1:])
db=sqlite3.connect(":memory:")
db.execute("create table a(fid text, y integer, d integer, seq integer, inc real, area real, primary key (y,fid,d))")
files={2023:"tdw2p.bytes",2024:"wmuhs.bytes"}
for y,archive in files.items():
 with ZipFile(root/archive) as z, z.open(f"Firegrowth_groups_v1_1_{y}.csv") as f:
  inp=csv.DictReader(io.TextIOWrapper(f,encoding="utf-8-sig",newline=""))
  db.executemany("insert into a values(?,?,?,?,?,?)",((r["ID"],r["year"],r["DOB"],r["fireday"],r["firearea"],r["cumuarea"]) for r in inp))
sql="""
with matched as (
 select t.y, t.fid, t.inc obs, p.area-q.area base,
        (p.area-q.area)+2*(sqrt(p.area)-sqrt(q.area))*(sqrt(p.area)-sqrt(q.area)) alt
 from a t join a p on (t.y,t.fid,t.d-1)=(p.y,p.fid,p.d)
 join a q on (t.y,t.fid,t.d-2)=(q.y,q.fid,q.d)
 where t.seq=p.seq+1 and t.seq=q.seq+2 and q.seq>=1
   and q.d>=1 and t.d<=case when t.y%4=0 then 366 else 365 end
   and q.area>0 and p.area>=q.area and t.area>=p.area and min(t.inc,p.inc,q.inc)>=0
   and abs(t.area-p.area-t.inc)<=.01 and abs(p.area-q.area-p.inc)<=.01
   and not exists(select 1 from a z where z.fid=t.fid and z.y!=t.y)
), byfire as (
 select y,fid,count(*) n,avg(abs(base-obs)) ep,avg(abs(alt-obs)) er
 from matched group by y,fid
)
select y,count(*),sum(n),avg(ep),avg(er) from byfire group by y order by y;
"""
a=db.execute(sql).fetchall()
k=json.loads((results/"result.json").read_text())
for c,r in zip(a,k["by_year"],strict=True):
 assert c[:3]==(r["year"],r["scored_fires"],r["scored_days"])
 assert math.isclose(c[3],r["equal_fire_mae_persistence_ha"],rel_tol=1e-12)
 assert math.isclose(c[4],r["equal_fire_mae_radial_ha"],rel_tol=1e-12)
assert all((r[3]-r[4])/r[3]>=.05 for r in a)==k["passed"]
print("Independent SQL checks:",a)
