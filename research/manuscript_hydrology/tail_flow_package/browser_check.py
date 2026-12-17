"""Navigate from the unzipped landing page at two widths without networking."""
import sys,json
from pathlib import Path
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve()
home=(root/"START_HERE.html").as_uri()
paths=["prototype/viewer.html","evidence/research/prototype/migori_evidence_panel/index.html","evidence/research/prototype/paired_service_view/Viewer.html"]
result=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sys.argv[2],headless=True,args=["--no-sandbox","--disable-dev-shm-usage","--allow-file-access-from-files"])
    for width,height in [(1140,900),(375,800)]:
        c=b.new_context(viewport={"width":width,"height":height},offline=True)
        page=c.new_page(); errors=[]; requests=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("request",lambda r:requests.append(r.url))
        for path in paths:
            page.goto(home)
            assert page.locator("h1").inner_text()=="Disaster relief under uncertainty"
            assert page.locator("body").evaluate("(el)=>el.scrollWidth")<=width
            assert page.locator('a[href="manuscript/Tail_Flow_Review.pdf#page=99"]').count()==1
            page.locator(f'a[href="{path}"]').click()
            page.wait_for_load_state("load")
            assert Path(unquote(urlsplit(page.url).path))==root/path
            assert len(page.locator("body").inner_text())>150
            result.append(dict(width=width,relative_path=path,title=page.title()))
        assert not errors and all(not u.startswith(("https:","http:")) for u in requests),(errors,requests)
        c.close()
    b.close()
print(json.dumps({"tested_navigation_clicks":len(result),"external_requests":0,"page_errors":0,"results":result},indent=2))
