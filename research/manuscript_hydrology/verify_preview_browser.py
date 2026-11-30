"""Open generated review HTML in offline Chromium and validate internal navigation."""
from pathlib import Path
from hashlib import sha256
import sys
from playwright.sync_api import sync_playwright
preview, exe = map(lambda x:Path(x).resolve(),sys.argv[1:])
assert sha256(exe.read_bytes()).hexdigest()=="1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=str(exe),args=["--disable-gpu"])
    for width,height in [(1000,900),(390,844)]:
        context=b.new_context(offline=True,viewport={"width":width,"height":height})
        net,errors=[],[]
        def deny(route):
            net.append(route.request.url)
            route.abort()
        context.route("http*://**",deny)
        page=context.new_page()
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(preview.as_uri(),wait_until="load")
        assert page.locator("table").count()==19
        assert page.locator("math").count()==106
        assert page.locator("img").evaluate_all("(imgs) => imgs.length===2 && imgs.every(i=>i.complete && i.naturalWidth>0)")
        assert page.locator("svg").evaluate_all("(imgs) => imgs.length===9 && imgs.every(i=>i.getBoundingClientRect().width>0)")
        link=page.get_by_role("link",name="Appendix J Hydrology and road evidence chain",exact=True)
        link.focus()
        page.keyboard.press("Enter")
        assert page.evaluate("location.hash")=="#appendix-j-hydrology-and-road-evidence-chain"
        title=page.locator("#appendix-j-hydrology-and-road-evidence-chain")
        assert title.is_visible()
        assert page.locator("body").evaluate("(el)=>el.scrollWidth<=el.clientWidth")
        assert not net and not errors
        print(f"{width}x{height}: offline pass; 19 tables; 106 MathML; 11 rendered graphics; zero page errors or HTTP attempts")
        context.close()
    b.close()
