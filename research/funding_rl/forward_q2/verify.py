"""Independently audit immutable metadata frame using SQLite and distinct fixtures."""
import csv
import gzip
from hashlib import sha256
from pathlib import Path
import json
import sqlite3
from collections import Counter
from datetime import date
from replay import normalize

p=Path(__file__).resolve().parent
rows=list(csv.DictReader((p/'PROVISIONAL_FRAME.tsv').open(),delimiter='\t'))
a=json.loads(gzip.decompress((p/'openfema_full.json.gz').read_bytes()))
raw=a['DisasterDeclarationsSummaries']
with sqlite3.connect(':memory:') as c:
    c.execute('create table input(k text, issued text, a text, z text, fy integer, t text)')
    c.executemany('insert into input values(?,?,?,?,?,?)',[(r['femaDeclarationString'],r['declarationDate'][:10],
        r['incidentBeginDate'][:10],(r['incidentEndDate'] or '')[:10],r['fyDeclared'],r['declarationType']) for r in raw])
    assert c.execute("select k,issued,a,z,count(*) from input group by k,issued,a,z order by k").fetchall()==[
        (r['declaration'],r['declared_utc_date'],r['incident_begin_utc_date'],r['incident_end_utc_date'],int(r['source_area_rows'])) for r in rows]
    assert c.execute("select count(*) from input where fy!=2026 or t!='DR' or issued<'2026-04-01' or issued>='2026-07-01'").fetchone()==(0,)
    assert c.execute("select count(distinct k) from input where a<'2026-04-01'").fetchone()==(19,)
    assert c.execute("select count(*) from (select distinct k,a,z from input) i join (select distinct k,a,z from input) j on i.k<j.k and i.a<=j.z and j.a<=i.z").fetchone()==(38,)
    assert all(c.execute("select date(?,'+3 years','+91 days')",(r['declared_utc_date'],)).fetchone()[0]==r['maturity_floor_first_later_day'] for r in rows)
assert len(rows)==27 and len(raw)==247
assert Counter(r['outcome_access'] for r in rows)=={'UNOPENED':27}
assert Counter(r['review_clock'] for r in rows)=={'UNVERIFIED':27}
assert Counter(r['conservative_purge_group'] for r in rows)=={
    'UNADJUDICATED':23,'E20260122-SOUTHERN-WINTER-STORM':2,'E202604-SINLAKU':2}
assert [(r['declaration'],r['cross_representation_status'],r['incident_end_utc_date'],r['gis_incident_end_utc_date'])
        for r in rows if r['cross_representation_status']!='MATCHED']==[
 ('DR-4918-NM','GIS_MISSING','2025-09-29',''),
 ('DR-4927-LA','GIS_DIFFERS','2026-06-24','2026-06-18')]
for change in [dict(fyDeclared=2025),dict(declarationType='EM'),dict(femaDeclarationString='DR-0-NN'),
               dict(declarationDate='2026-07-01T00:00:00Z'),dict(declarationDate='2026-04-01T00:00:00-01:00'),
               dict(incidentEndDate='2020-01-01T00:00:00Z'),dict(incidentBeginDate='2080-01-01T00:00:00Z'),
               dict(unexpected_field=None)]:
    try:
        normalize(raw[0]|change)
    except ValueError:
        pass
    else:
        raise AssertionError(change)
print('PASS: 247 metadata rows, 27 distinct declarations, 19 pre-April incident starts, 38 overlapping pairs, 8 rejected gate fixtures')

# Optional exact document-level corroboration of two discordant rows.
if (p/'notices.html').is_file():
    import re
    doc=(p/'notices.html').read_bytes()
    assert sha256(doc).hexdigest()=='015afd7f6993233aa98033e16ac29cbf3d768bb1de8361c3b95f69fd8cdc1250'
    chunks=re.split(r'\[Internal Agency Docket No\. FEMA-([0-9]+)-DR\]',doc.decode('utf-8',errors='replace'))
    keyed=[(k,' '.join(s.split())) for k,s in zip(chunks[1::2],chunks[2::2],strict=True)]
    assert any(k=='4918' and s.startswith('Pueblo of Acoma; Major Disaster') and
               'September 28 to September 29, 2025' in s and 'June 30, 2026' in s for k,s in keyed)
    assert any(k=='4927' and s.startswith('Louisiana; Major Disaster') and
               'June 17 to June 18, 2026' in s for k,s in keyed)
    assert any(k=='4927' and s.startswith('Louisiana; Amendment No. 2') and
               'issued August 3, 2026' in s and 'June 17 to June 24, 2026' in s for k,s in keyed)
    print('PASS: three matched docket sections in exact Federal Register copy')
