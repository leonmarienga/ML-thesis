from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

path=Path(__file__).with_name("index.html").as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sys.argv[1] if len(sys.argv)>1 else None,args=["--no-sandbox"])
    for width in (320,375,1200):
        c=b.new_context(viewport={"width":width,"height":900},offline=True)
        page=c.new_page(); errors=[]; net=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("request",lambda r:net.append(r.url) if r.url.startswith(("https:","http:")) else None)
        page.goto(path)
        assert page.locator("#status").inner_text()=="Unresolved"
        assert page.locator("#rows tr").count()==3
        page.keyboard.press("Tab")
        assert page.evaluate("document.activeElement.id")=="part"
        page.keyboard.press("ArrowDown")
        assert page.locator("#label1").inner_text()=="District AB"
        assert page.locator("#status").inner_text()=="Infeasible"
        page.select_option("#part","bc")
        page.select_option("#stock","10")
        page.fill("#second","6")
        assert page.locator("#status").inner_text()=="Guaranteed"
        assert page.locator("#rows tr").nth(1).inner_text().split()==["B","4","2","2–2"]
        page.fill("#second","")
        assert page.locator("#status").inner_text()=="Invalid receipt"
        assert not page.locator("#bounds").is_visible()
        assert page.evaluate("document.documentElement.scrollWidth")<=width
        assert not errors and not net
        c.close()
    b.close()
print("12 browser verdict checks at 320, 375 and 1200 px; keyboard, no overflow, no network and no page errors.")
