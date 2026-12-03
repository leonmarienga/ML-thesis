from datetime import datetime, timedelta
from pathlib import Path
from hashlib import sha256
import csv
import sys

from replay import boundary
p=Path(__file__).parent
def read(name):
    return list(csv.DictReader((p/name).open(),delimiter='\t'))
expect={
    'DR-4898-TN':'2026-02-07T06:00:00+00:00',
    'DR-4899-MS':'2026-02-08T06:00:00+00:00',
    'DR-4900-LA':'2026-02-19T18:20:42+00:00',
}
rows=read('CUTS.tsv')
assert len(rows)==9
for k,v in expect.items():
    own=[x for x in rows if x['declaration']==k]
    assert [x['passes_documentary_convention'] for x in own]==['0','1','1']
    assert all(x['verified_live_receipt']=='0' for x in own)
    for x,shift in zip(own,(-1,0,1)):
        assert datetime.fromisoformat(x['cutoff_utc'])-datetime.fromisoformat(v)==timedelta(seconds=shift)
ann={x['key']:x for x in read('ANNOUNCEMENTS.tsv')}
for x in [ann['tn_tema'],ann['tn_pre'],ann['ms_request'],ann['ms_dhs'],ann['la_ops'],
    {**ann['la_notice'],'modified_field':'2026-02-19T18:20:39+00:00'},
    {**ann['la_notice'],'published_field':'2026-02-19T18:20:40'},
    {**ann['la_notice'],'published_field':'2026-02-20T18:20:40+00:00'}]:
    try: boundary(x)
    except ValueError: pass
    else: raise AssertionError("Invalid candidate was accepted")
if len(sys.argv)>1 and sys.argv[1]=='--captures':
    for row in read('CAPTURES.tsv'):
        raw=(p/'raw'/row['key']).read_bytes()
        assert sha256(raw).hexdigest()==row['sha256'] and len(raw)==int(row['bytes'])
    def contains(file, *terms):
        s=(p/'raw'/file).read_text()
        assert all(term in s for term in terms),file
    contains('ms_release','2026-02-07T12:00:00Z','February 7, 2026',
        'approves Public Assistance for 38 counties','FEMA%20MS%20Major%20Disaster%20Declaration%20020626.pdf')
    contains('ms_notice','2026-02-07T12:00:00Z','February 7, 2026')
    contains('ms_request','2026-02-03T22:36:11+00:00')
    contains('la_notice','2026-02-19T18:20:40+00:00','2026-02-19T18:20:42+00:00','February 19, 2026')
    contains('ms_dhs.txt','FEMA-4899-DR','February 6, 2026')
    contains('la_ops.txt','FEMA-4900-DR-LA','Date Approved: Feb 18','February 20, 2026')
print('Nine cutoff fixtures and eight expected candidate rejections passed.')
