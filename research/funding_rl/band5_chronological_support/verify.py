"""Cross-check roster and support with SQLite rather than Python filtering."""
import csv, sqlite3, sys
with open(sys.argv[1],newline='') as f:
    source=list(csv.DictReader(f))
with open(sys.argv[2],newline='') as f:
    table=list(csv.DictReader(f))
db=sqlite3.connect(':memory:')
db.execute('create table cases (id text, fy int, incident text, band int, ds text, de text, dd text, eg text)')
db.executemany('insert into cases values(?,?,?,?,?,?,?,?)',[(r['disasterNumber'],int(r['fyDeclared']),r['incidentType'],int(r['actual_band']),r['start'][:10],r['end'][:10],r['declaration'][:10],r['event_group']) for r in source])
db.execute("create view cohort as select * from cases where incident != 'Biological' and dd >= '2012-10-01'")
def grouped(where, *args):
    sql="select count(*),sum(band=4),count(distinct case when band=4 then eg end) from cohort where "
    return [x or 0 for x in db.execute(sql+where,args).fetchone()]
def cols(r, prefix):
    return [int(r[prefix+s]) for s in ['declarations','band5_declarations','band5_archived_group_ids']]
assert len(table)==12
for r in table:
    y=int(r['first_held_fy'])
    held=grouped('fy>=?',y)
    train=grouped("fy<? and coalesce(nullif(de,''),ds)<(select min(min(ds,dd)) from cohort where fy=?) and eg not in (select eg from cohort where fy=?)",y,y,y)
    assert held==cols(r,'held_') and train==cols(r,'first_fold_train_'), (y,held,train)
    ids=[z[0] for z in db.execute('select id from cohort where fy>=? and band=4 order by id',(y,))]
    assert '|'.join(ids)==r['held_band5_declaration_ids']
print('SQLite independently verified all 12 cutoff rows.')
