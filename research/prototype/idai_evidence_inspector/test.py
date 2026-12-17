import csv, hashlib, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
rows=list(csv.DictReader((p/'CLOCKS.csv').open()))
filters={'all':rows,'road':[r for r in rows if r['kind'] not in ('rule','reported passage')],
         'caia':[r for r in rows if r['kind']=='reported passage'],'rules':[r for r in rows if r['kind']=='rule']}
assert [len(v) for v in filters.values()]==[9,6,1,2]
total=0
with sync_playwright() as c:
    b=c.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
    for w in (320,390,1180):
        page=b.new_page(viewport={'width':w,'height':850},offline=True)
        errors=[];network=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda e:network.append(e.url) if e.url.startswith(('http:','https:')) else None)
        page.goto((p/'index.html').as_uri())
        for filter,records in filters.items():
            page.select_option('#scope',filter)
            assert not page.locator('#json').is_visible() and not page.input_value('#json')
            assert page.locator('#rows li').count()==len(records)
            assert page.locator('#rows a').evaluate_all('(a)=>a.map(e=>e.href)')==[r['url'] for r in records]
            assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
            page.get_by_role('button',name='Prepare evidence export').press('Enter')
            assert page.locator('#json').is_visible()
            result=json.loads(page.input_value('#json'))
            assert result['records']==records and result['filter']==filter
            assert not any(result[key] for key in ('delivery_verified','decision_time_receipt_verified','dispatch_authority'))
            assert result['source_sha256']==hashlib.sha256((p/'CLOCKS.csv').read_bytes()).hexdigest()
            if filter=='rules': assert all(t in page.locator('#scope-note').inner_text() for t in ('48 hours','24 hours','No verified supersession'))
            if filter=='road': assert 'heavy-truck alert names N6, not Caia–Beira' in page.locator('#scope-note').inner_text()
            total+=1
        assert not errors and not network
        page.close()
    print(json.dumps({'chromium':b.version,'widths':[320,390,1180],'filter_exports':total,'network_requests':0,'page_errors':0},sort_keys=True))
    b.close()
