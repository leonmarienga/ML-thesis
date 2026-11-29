import csv,datetime,hashlib,html,json,re,sys
from pathlib import Path
rows=json.loads(Path(sys.argv[1]).read_text())
p=Path(sys.argv[2])
h=lambda b:hashlib.sha256(b).hexdigest()
assert len(rows)==8
rset={r['storm_id'] for r in csv.DictReader(open('roster.csv'))}
assert {r['storm_id'] for r in rows}==rset
for i in sorted(rset):
    raw=(p/(i+'-index.html')).read_text()
    edges=[int(n) for n in re.findall(r'fstadv\.(\d+)\.shtml',raw)]
    assert [r['edition'] for r in rows if r['storm_id']==i]==edges[-2:]
for r in rows:
    source=p/r['url'].rsplit('/',1)[-1]
    assert h(source.read_bytes())==r['official_source_sha256']
    assert r['storm_id'] in html.unescape(source.read_text())
    for c in r['matching_identity_rows']:
        assert c['storm']==r['storm_id'] and c['nominal']==r['nominal'] and c['number']==r['edition']
        raw=(p/(c['id']+'.txt')).read_text()
        if c['wmo']:
            dt=datetime.datetime.fromisoformat(c['wmo'])
            assert re.search(r'^WTNT[0-9]{2} '+c['issuer']+' '+dt.strftime('%d%H%M')+r'(?: [A-Z]{3})?[ \t]*$',raw,re.M)
    assert r['match']==(not r['reasons'])
print('Verified 8 frozen fixture identities, the source hashes, flagged state, and extracted WMO header fields.')
