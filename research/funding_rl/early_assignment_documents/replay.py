"""Check exact local documentary captures and exclusion categories."""
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
import csv, json, re, subprocess, sys
here=Path(__file__).resolve().parent
stage=Path(sys.argv[1])
def digest(p):return sha256(p.read_bytes()).hexdigest()
for d,n in (line.split() for line in (here/'CAPTURE_SHA256.txt').read_text().splitlines()):
    assert digest(stage/n)==d,n
def pdf(name,p):
    x=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-layout',stage/name,'-'],capture_output=True,check=True)
    return ' '.join(x.stdout.decode().split())
for name,p,anchors in (
    ('gao.pdf',15,('$1.07 billion for mission assignments','1989 through 1994','constant 1995 dollars')),
    ('gao.pdf',16,('public assistance costs of the Northridge earthquake alone will exceed $3.4 billion',)),
    ('house.pdf',99,('187 mission assignments','before fiscal year 1994','$143 million')),
    ('midwest.pdf',21,('$12 billion to $16 billion','damage estimates')),
):
    t=pdf(name,p)
    for needle in anchors:
        assert needle in t,(name,needle)
ca=(stage/'ca_amend.html').read_text()
ca2=(stage/'ca_amend_1995.html').read_text()
assert all(s in ca for s in ('FEMA-1008-DR','dated January 17, 1994','January 25, 1994','90 percent','100 percent'))
assert all(s in ca2 for s in ('FEMA-1008-DR','March 20, 1995'))
mo=re.sub(r'<!--.*?-->|<[^>]+>',' ',(stage/'mo_sema.html').read_text())
assert re.search(r'1993\s+07/09\s+Flooding, Severe Storm\s+995',mo)
req=(stage/'request.html').read_text()
assert all(x in req for x in ('$6.8 billion in emergency funding','Midwest floods in nine states','$4.9 billion is related to'))
with (here/'TYPES.tsv').open() as f:
    records=list(csv.DictReader(f,delimiter='\t'))
assert len(records)==len({r['evidence'] for r in records})==10
statuses={'locator','metadata','noncomparable'}
assert set(r['status'] for r in records)==statuses and all(r['missing_for_target'] for r in records)
ends={}
for key,d in [('DR995',date(1993,7,9)),('DR1008',date(1994,1,17))]:
    h=d.replace(year=d.year+3)
    ends[key]=[h.isoformat(),(h+timedelta(days=90)).isoformat()]
assert ends=={'DR995':['1996-07-09','1996-10-07'],'DR1008':['1997-01-17','1997-04-17']}
print(json.dumps({'exact_local_captures':8,'typed_evidence_records':len(records),
                  'eligible_labels':0,'horizon_and_accounting_followup':ends},sort_keys=True))
