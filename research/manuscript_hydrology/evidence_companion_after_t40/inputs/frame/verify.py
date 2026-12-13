"""Independent SQLite grouping and interval cross-join, plus exact notice identity."""
from hashlib import sha256
import csv
import json
from pathlib import Path
import re
import sqlite3
import sys

root=Path(sys.argv[1])
data=(root/"openfema.json").read_text()
result=json.loads((root/"RESULTS.json").read_text())
cx=sqlite3.connect(":memory:")
cx.executescript("CREATE TABLE current(id, decl, beg, end, title, fy);CREATE TABLE prior(id,beg,end);")
cx.execute("""INSERT INTO current SELECT
 value->>'femaDeclarationString',substr(value->>'declarationDate',1,10),substr(value->>'incidentBeginDate',1,10),
 substr(value->>'incidentEndDate',1,10),value->>'declarationTitle',value->>'fyDeclared'
 FROM json_each(?, '$.DisasterDeclarationsSummaries')""",(data,))
assert cx.execute("SELECT count(*),count(distinct id),count(distinct fy),min(fy) FROM current").fetchone()==(68,13,1,2027)
keys=cx.execute("""SELECT id,count(*),min(decl),min(beg),min(end),min(title),
 date(min(decl),'+3 years','+91 days') FROM current GROUP BY id ORDER BY id""").fetchall()
assert keys==[(r["declaration"],r["openfema_area_rows"],r["declared"],r["incident_begin"],
               r["incident_end"],r["title"],r["first_later_maturity_day"]) for r in result["roster"]]
with (root/"PINNED_PRIOR.tsv").open() as f:
    cx.executemany("INSERT INTO prior VALUES(?,?,?)",((r["declaration"],r["incident_begin_utc_date"],r["incident_end_utc_date"] or None) for r in csv.DictReader(f,delimiter="\t")))
pairs=cx.execute("""SELECT distinct p.id,c.id FROM prior p JOIN current c ON
 p.beg<=c.end AND c.beg<=p.end ORDER BY c.id,p.id""").fetchall()
assert pairs==list(map(tuple,result["case_interval_triage_pairs"])) and len(pairs)==27
assert json.loads((root/"gis.json").read_text())["features"]==[]
assert result["strict_source_agreement"] is False and result["mirror_missing"]==[r[0] for r in keys]
assert result["roster"][-1]["incident_end"] is None
assert result["firm_episode_pair"]==["DR-4931-MP","DR-4946-GU"]
if len(sys.argv)==4:
    gu,mp=[Path(v).read_bytes() for v in sys.argv[2:]]
    assert sha256(gu).hexdigest()=="8754c575ec94e0d028f7e66e95a4877ea55113997fb16b29ba9b9a3d9d2b667b"
    assert sha256(mp).hexdigest()=="015afd7f6993233aa98033e16ac29cbf3d768bb1de8361c3b95f69fd8cdc1250"
    a=" ".join(gu.decode().split())
    b=" ".join(mp.decode().split()).split("[Internal Agency Docket No. FEMA-4931-DR]",1)[1].split("[Internal Agency Docket No.",1)[0]
    assert "FR Doc No: 2026-20983" in a and "Small Business Administration." in a
    assert "FEMA-4946-DR" in a and "Incident: Super Typhoon Bavi." in a
    assert "Incident Period: July 4, 2026 through July 12, 2026." in a
    assert "Northern Mariana Islands" in b and "dated August 3, 2026" in b
    assert re.search(r"Super Typhoon Bavi during the period of (?:\[\[Page 61578\]\] )?July 4 to July 12, 2026",b)
print("68 projected rows, 13 distinct declarations, 27 date-overlap leads, zero GIS matches.")
