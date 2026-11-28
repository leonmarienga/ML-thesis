"""Independently prove the paired gate with direct SQLite date joins."""
import csv
import json
import math
import sqlite3
import sys

sources, outputs = sys.argv[1:]
con=sqlite3.connect(":memory:")
con.execute("CREATE TABLE data(d TEXT, r TEXT, n INTEGER, PRIMARY KEY (d,r))")
with open(sources,encoding="utf-8-sig",newline="") as handle:
    con.executemany("INSERT INTO data VALUES (?,?,?)",
                    ((i["report_date"],i["gacc"],i["personnel"]) for i in csv.DictReader(handle)))
cur=con.execute("""
WITH paired AS (
 SELECT SUBSTR(y.d,1,4) yr, y.r zone,
        ABS(y.n - x.n) p0, ABS(y.n - MAX(0, 1.5*x.n-0.5*w.n)) p1
   FROM data y
   JOIN data x ON x.r=y.r AND x.d=DATE(y.d,'-1 day')
   JOIN data w ON w.r=y.r AND w.d=DATE(y.d,'-2 day')
  WHERE SUBSTR(y.d,1,4) IN ('2022','2024')
    AND SUBSTR(y.d,6) BETWEEN '08-01' AND '10-31'
    AND y.r IN ('AICC','EACC','GBCC','NRCC','NWCC','ONCC','OSCC','RMCC','SACC','SWCC')
    AND TYPEOF(y.n)='integer' AND TYPEOF(x.n)='integer' AND TYPEOF(w.n)='integer'
    AND y.n>=0 AND x.n>=0 AND w.n>=0
), regions AS (
 SELECT yr,zone,COUNT(*) n,AVG(p0) m0,AVG(p1) m1 FROM paired GROUP BY yr,zone
)
SELECT yr,COUNT(*),SUM(n),AVG(m0),AVG(m1) FROM regions GROUP BY yr ORDER BY yr;
""")
answer=cur.fetchall()
with open(outputs,encoding="utf-8") as fh:
    expected=json.load(fh)
assert len(answer)==len(expected["by_season"])==2
for (y, n, count, a, b), exp in zip(answer,expected["by_season"],strict=True):
    assert (int(y),n,count)==(exp["season"],exp["n_gacc"],exp["n_scored"])
    assert math.isclose(a,exp["p0_mae_equal_gacc"],rel_tol=1e-13)
    assert math.isclose(b,exp["p1_mae_equal_gacc"],rel_tol=1e-13)
    assert math.isclose((a-b)/a,exp["fractional_improvement"],rel_tol=1e-13)
assert all((z[3]-z[4])/z[3]>=.05 for z in answer)==expected["passes_advance"]
print("Independent SQLite date-join matches both seasonal comparisons and the advancement decision:",answer)
