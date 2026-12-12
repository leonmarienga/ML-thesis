"""Chromium end-to-end replay and actual file:// JSON downloads."""
import json,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright

data=json.loads(Path(sys.argv[1]).read_text())
url=Path('VIEWER.html').resolve().as_uri()
names=['direct','detour','receipt','issue_diagnostic']
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get("CHROMIUM"),args=["--disable-dev-shm-usage"])
    print('Chromium',browser.version)
    for width in (1180,360):
        context=browser.new_context(viewport={'width':width,'height':860},accept_downloads=True,offline=True)
        page=context.new_page(); errors=[]; external=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.on('request',lambda req:external.append(req.url) if not req.url.startswith(('file:','blob:','data:')) else None)
        page.goto(url)
        assert page.locator('#scenario').inner_text()=='Case 34 of 60'
        assert page.locator('#visibility').inner_text().startswith('Decision at t4. No report available.')
        assert 'issued t3, received t5' in page.locator('#timing').inner_text()
        assert '3 of 3' in page.locator('[data-rule="issue_diagnostic"] .count').inner_text()
        assert '0 of 3' in page.locator('[data-rule="receipt"] .count').inner_text()
        page.locator('#da').focus();page.keyboard.press('ArrowDown')
        assert 'Decision at t5. Report available: CLOSED.' in page.locator('#visibility').inner_text()
        # Download once per isolated browser context; Chromium can block repeated automatic saves.
        dl_case=34 if width==1180 else 39
        if width==1180:
            page.locator('#example').focus();page.keyboard.press('Enter')
        assert page.locator("#scenario").inner_text()==f"Case {dl_case} of 60"
        with page.expect_download(timeout=8000) as info:
            page.locator('#save').click()
        d=info.value
        assert d.suggested_filename==f'rq4-receipt-clock-case-{dl_case}.json'
        assert json.loads(d.path().read_text())['rows']==data[4*(dl_case-1):4*dl_case]
        d.delete()
        page.evaluate('''() => {
            const create=URL.createObjectURL;
            URL.createObjectURL=function(blob){window.lastExport=blob.text();return create.call(URL,blob)};
            document.addEventListener('click', e=>{if(e.target instanceof HTMLAnchorElement && e.target.download)e.preventDefault()},true);
        }''')
        page.locator('#example').focus();page.keyboard.press('Enter')
        assert page.locator('#scenario').inner_text()=='Case 34 of 60'
        page.screenshot(path=f'preview-{width}.png',full_page=True)
        assert 'wins in 2, ties in 45, and loses in 13' in page.locator('#paired').inner_text()
        assert all(k in page.locator('#aggregate').inner_text() for k in ('30/60','10/60','19/60','18/60'))
        for name in ('#ab','#detour','#da','#report'):
            page.locator(name).select_option(index=0)
        assert page.locator('#previous').is_disabled()
        for i in range(60):
            chosen=data[4*i:4*i+4]
            assert page.locator('#scenario').inner_text()==f'Case {i+1} of 60'
            assert page.locator('#visibility').inner_text().startswith(f"Decision at t{chosen[0]['cutoff']}.")
            assert ('Report available:' in page.locator('#visibility').inner_text())==chosen[0]['visible']
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            for j,rule in enumerate(names):
                item=chosen[j]; card=page.locator(f'[data-rule="{rule}"]')
                assert card.locator('.count').inner_text()==f"{item['delivered'][1]} of 3 crates for B on time"
                expected=[
                    'A → B' if item['route']=='direct' else 'A → depot',f"{item['total']} of 8 crates",
                    str(item['late'][1]), str(25*item['min4'])+'% of demand',item['status'][0].replace('_',' '),str(item['drive'])]
                actual=card.locator('dd').all_text_contents()
                assert actual==expected,(i,rule,actual,expected)
                assert card.locator('details li').count()==sum(map(len,item['legs']))
                for text, leg in zip(card.locator('details li').all_text_contents(),sum(item['legs'],[])):
                    assert f'from t{leg[1]}' in text
                    assert (': blocked' in text)==(leg[2] is None)
                    if leg[2] is not None:
                        assert f'arrives t{leg[2]}, completes t{leg[3]}; {leg[4]} on time, {leg[5]} late.' in text
            page.locator('#save').click()
            saved=json.loads(page.evaluate('window.lastExport'))
            assert saved['schema']=='rq4-receipt-clock-replay-v1'
            assert saved['source_commit']=='54abb5d3a8719512cff90ee6303a0a01426ad670'
            assert saved['case_number']==i+1 and saved['site_order']==['A','B','C']
            assert saved['admissible_report_at_decision']==(chosen[0]['report'][0] if chosen[0]['visible'] else None)
            assert saved['diagnostic_rule_not_admissible']=='issue_diagnostic'
            assert saved['rows']==chosen
            if i<59:page.locator('#next').click()
        assert page.locator('#next').is_disabled()
        page.locator('#previous').focus();page.keyboard.press('Enter')
        assert page.locator('#scenario').inner_text()=='Case 59 of 60'
        page.locator('[data-rule="receipt"] summary').focus();page.keyboard.press('Enter')
        assert page.locator('[data-rule="receipt"] details').evaluate('(e)=>e.open')
        assert not errors and not external,(errors,external)
        print(f'{width}px: 60 cases, 240 policy panels, 60 exact JSON payloads and one actual download; keyboard, no overflow, no external requests or page errors.')
        context.close()
    browser.close()
