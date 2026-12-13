"""Check original sealed HTML in Chromium, without changing browser logic."""
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
from check_snapshot import convert

original, out=map(Path,sys.argv[1:])
assert sha256(original.read_bytes()).hexdigest()=='0a2ba3abf67ee245b50659d73b7b4973911bf72c8d8dd014bff585d2ba153522'
out.mkdir(exist_ok=False)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'])
    print('Chromium',b.version)
    for width in (1180,320):
        ctx=b.new_context(viewport={'width':width,'height':850},offline=True)
        p=ctx.new_page(); errors=[]; external=[]; n=0
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
        p.goto(original.resolve().as_uri())
        for mode in ('issued','review'):
            p.locator(f'input[value={mode}]').check()
            for k in (8,9,16,17,29,30,38,39,42,60):
                p.locator('#cutoff').focus()
                p.keyboard.press('Home')
                if k==60:p.keyboard.press('End')
                else:p.locator('#cutoff').evaluate('(el,k)=>{el.value=k;el.dispatchEvent(new Event("input",{bubbles:true}));}',k)
                assert p.locator('#snapshot-text').input_value()==''
                p.locator('#save').focus(); p.keyboard.press('Enter')
                field=p.locator('#snapshot-text')
                assert field.is_visible() and field.evaluate('e=>e.selectionStart===0 && e.selectionEnd===e.value.length')
                raw=field.input_value().encode()
                x=convert(raw)
                assert len(x['issued_ids'])==p.locator('#rows article').count()
                assert x['mode']==mode and x['cutoff_utc'][11:16]==('23:00' if k==60 else f'22:{k:02d}')
                assert ('later_assessment_only' in x)==(mode=='review')
                assert x['decision_time_lead_minutes'] is None and x['recipient_receipt_status']=='unverified'
                if mode=='review':
                    a=x['later_assessment_only']
                    assert a['original_target_warning_in_issued_list']==(k>=17)
                    assert len(a['nws_endpoint_intervals'])==len(a['other_source_events'])==3
                if k==30:
                    path=out/f'{mode}.json'
                    if path.exists(): assert path.read_bytes()==raw
                    else: path.write_bytes(raw)
                p.locator('#save').focus();p.keyboard.press('Enter')
                assert not field.is_visible() and field.input_value()==''
                n+=1
        assert not errors and not external, (errors,external)
        print(f'{width}px: {n} original copied snapshots reconciled; no external requests or browser errors.')
        ctx.close()
    b.close()

raw=(out/'review.json').read_bytes()
native=json.loads(raw)
def mutation(path, value, obj):
    for key in path[:-1]: obj=obj[key]
    obj[path[-1]]=value
edits=[
    (['evidence_commit'],'0'*40), (['issued_products',1,'sha256'],'0'*64),
    (['issued_products',6,'warning_coordinates'],'0 0'), (['mode'],'issued'),
    (['cutoff_utc'],'22:29'), (['rule'],'Recipient received all warnings.'),
    (['retrospective','issue_to_nws_events_minutes'],[17,19,22]),
    (['retrospective','events',5,'meaning'],'First touchdown.'),
    (['receipt_at'],'22:17'),
]
for path,value in edits:
    copy=deepcopy(native);mutation(path,value,copy)
    try: convert(json.dumps(copy).encode())
    except ValueError: pass
    else: raise AssertionError(path)
try: convert(raw.replace(b'"mode": "review"',b'"mode": "issued", "mode": "review"'))
except ValueError: pass
else: raise AssertionError('duplicate mode allowed')
print('10 mutations rejected: version, digest, coordinates, stale mode and cutoff, receipt assertions, elapsed interval, event meaning, new and duplicate fields.')
