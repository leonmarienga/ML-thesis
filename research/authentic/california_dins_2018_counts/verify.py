import json, sqlite3
from fractions import Fraction
from pathlib import Path

d=json.loads(Path(__file__).with_name("aggregate.json").read_text())
assert len(d["rows"]) == 13
con=sqlite3.connect(":memory:")
con.execute("create table grades (incident text, county text, grade text, n integer check(n > 0), primary key(incident,county,grade))")
con.executemany("insert into grades values (?,?,?,?)",[(r["INCIDENTNUM"],r["COUNTY"],r["DAMAGE"],r["N"]) for r in d["rows"]])
assert {r["INCIDENTSTARTDATE"] for r in d["rows"]} == {1541635200000}
assert dict(con.execute("select incident,sum(n) from grades group by incident")) == d["totals"]
q="""select incident, sum(case when grade='Destroyed (>50%)' then n else 0 end),
sum(case when grade in ('Major (25-50%)','Minor (10-25%)','Affected (>0-10%)') then n else 0 end),
sum(case when grade='No Damage' then n else 0 end) from grades group by incident order by incident"""
assert list(con.execute(q)) == [('CABTU 016737',18804,754,4066),('CALAC 33891',1643,364,0)]
# Counterfactual added undamaged records; not an estimate of missing structures.
camp=Fraction(18804,23624)
assert Fraction(1643,2007+57) > camp > Fraction(1643,2007+58)
print("13 aggregate cells; both service totals, both damage subtotals and reversal boundary verified.")
