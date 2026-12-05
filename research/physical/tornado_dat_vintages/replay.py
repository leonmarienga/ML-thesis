"""Rebuild archive-vintage rows; optional full capture verification."""
from base64 import b64decode
from datetime import datetime,UTC
from hashlib import sha256
from pathlib import Path
import csv,io,json,sys

here=Path(__file__).resolve().parent
expected={n:h for h,n in (x.split() for x in (here/'CAPTURE_SHA256.txt').read_text().splitlines())}
raw=json.loads((here/'HISTORY_RAW.json').read_text())
ids=(1290283,1293083,1326700)
versions=('2021-12-12','2021-12-17','2022-01-01','2022-03-01','2024-01-01','current')
def valid(data,name):
    assert sha256(data).hexdigest()==expected[name], name
    return data
def parse(data):
    d=json.loads(data)
    assert not d.get('error') and not d.get('exceededTransferLimit')
    a=[x['attributes'] for x in d['features']]
    assert len({x['objectid'] for x in a})==len(a)
    return a
def utcstamp(ms):
    return datetime.fromtimestamp(ms/1000,UTC).isoformat(timespec='seconds') if ms is not None else ''
def epoch(t):
    return int(datetime.fromisoformat(t).replace(tzinfo=UTC).timestamp()*1000)
f=io.StringIO()
writer=csv.writer(f,delimiter='\t',lineterminator='\n')
writer.writerow(('snapshot_utc_midnight','id','present','length','rating','offices','event_date','created_date','last_edited_date'))
assert set(raw)=={f'history_{s}.json' for s in versions}
for s in versions:
    name=f'history_{s}.json'
    by_id={a['objectid']:a for a in parse(valid(b64decode(raw[name],validate=True),name))}
    assert set(by_id)<=set(ids)
    for oid in ids:
        a=by_id.get(oid)
        if a:
            if s!='current':
                assert a['created_date']<=epoch(s) and a['last_edited_date']<=epoch(s)
            writer.writerow((s,oid,'yes',a['length'],a['efscale'],a['wfo'] or '',*(utcstamp(a[k]) for k in ('stormdate','created_date','last_edited_date'))))
        else:
            writer.writerow((s,oid,'no','','','','','',''))
if len(sys.argv)>1:
    root=Path(sys.argv[1])
    for n in expected:
        valid((root/n).read_bytes(),n)
    def load(n):return json.loads((root/n).read_bytes())
    old=parse((root/'lines.json').read_bytes())
    now=parse((root/'tokens.json').read_bytes())
    assert len(old)==load('line_count.json')['count']==33
    assert len(now)==load('tokens_count.json')['count']==36
    target={'LMK','MEG','PAH'}
    assert all(x['wfo'] in target for x in old)
    assert all(set(x['wfo'].split(','))&target for x in now)
    extra={x['objectid'] for x in now}-{x['objectid'] for x in old}
    assert extra=={1287483,1290283,1293083}
    assert {x['objectid'] for x in parse((root/'lines_sensitivity.json').read_bytes())}=={1290283,1293083}
    assert load('lines_metadata.json')['archivingInfo']['supportsQueryWithHistoricMoment']
    assert all(x['edit_time'] is None for x in now)
    for cut,created in [('2021-12-11T12:00',0),('2021-12-12',1),('2021-12-13',1),('2021-12-17',21),('2022-01-01',35)]:
        t=epoch(cut)
        assert [sum(x[k]<=t for x in now) for k in ('stormdate','created_date','last_edited_date')]==[36,created,0]
sys.stdout.write(f.getvalue())
