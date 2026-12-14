import os
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    totals=[]
    for width in (320,390,1180):
        page=b.new_page(viewport={'width':width,'height':850},offline=True)
        net=[]; errors=[]
        page.on('request',lambda r: net.append(r.url) if r.url.startswith(('http:','https:')) else None)
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        assert page.locator('#records li').count()==5
        assert 'Unavailable' in page.locator('#claims').inner_text()
        page.get_by_role('button',name='Generate copyable snapshot').click()
        assert json.loads(page.locator('textarea').input_value())['cutoff'] is None
        page.locator('#mode').select_option('fictional')
        assert not page.locator('textarea').is_visible()
        control=page.locator('#cutoff')
        state=page.locator('#claims dd').first
        control.focus()
        control.press('Home')
        assert state.inner_text()=='Unknown'
        control.press('ArrowRight')
        assert state.inner_text()=='Closed by notice'
        for minute,expected in [(585,'Closed by notice'),(600,'Closed by notice'),(659,'Closed by notice'),(660,'Reopened by notice')]:
            control.fill(str(minute))
            assert state.inner_text()==expected
            if minute<660: assert 'reopening' not in page.locator('#records').inner_text()
        page.get_by_role('button',name='Generate copyable snapshot').click()
        data=json.loads(page.locator('textarea').input_value())
        assert data['claims']['Physical access']=='Unverified' and not data['dispatch_authority']
        page.locator('#asset').select_option('other')
        assert state.inner_text()=='Unknown' and not page.locator('textarea').input_value()
        assert 'detour report' in page.locator('#records').inner_text()
        assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
        page.locator('#mode').select_option('historical')
        assert 'Fictional' not in page.locator('#records').inner_text()
        assert page.locator('#records li').count()==5 and not page.locator('#fictional').is_visible()
        assert not net and not errors
        totals.append(width)
        page.close()
    print(json.dumps({'tested_widths':totals,'chromium':b.version,'network_requests':0,'page_errors':0},sort_keys=True))
    b.close()
