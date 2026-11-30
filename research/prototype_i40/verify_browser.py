"""Actual offline Chromium smoke test for the I-40 panel and original metrics."""
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

base, viewer, exe, out = map(Path,sys.argv[1:])
assert digest(base) == "9ddf0fedf618e7e9e3df5a194890ecb1f88883d4a48a4917cba2d423f7e84203"
assert digest(viewer) == "79267249b7ef9d1375ca72dac3a19a184ad32964864b6efcba9cad5732d5c8e0"
assert digest(exe) == "1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af"
out.mkdir(parents=True,exist_ok=True)
states={"initial":["Blocked","Blocked","Blocked"],
        "restricted":["Eligible","Blocked","Not authorized"],
        "reclosed":["Blocked","Blocked","Blocked"],
        "unknown":["Not authorized","Not authorized","Not authorized"]}
record={"playwright":version("playwright"),"chromium_sha256":digest(exe),"build_sha256":digest(viewer),"viewports":[]}
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=str(exe.resolve()),args=["--disable-gpu"])
    record["chromium"]=browser.version
    for width,height in ((1000,900),(390,844)):
        context=browser.new_context(viewport={"width":width,"height":height},offline=True)
        requests,errors=[],[]
        def deny(route):
            requests.append(route.request.url)
            route.abort()
        context.route("http*://**",deny)
        page=context.new_page()
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(base.resolve().as_uri())
        original=page.locator("#track-a-score").inner_text()
        assert original
        original_veto=page.locator("#veto-rows").inner_text()
        assert original_veto
        page.goto(viewer.resolve().as_uri())
        assert page.locator("#track-a-score").inner_text()==original
        assert page.locator("#veto-rows").inner_text()==original_veto
        page.get_by_role("link",name="I-40 vehicle eligibility").focus()
        page.keyboard.press("Enter")
        assert page.evaluate("location.hash")=="#i40-case"
        page.keyboard.press("Tab")
        assert page.evaluate("document.activeElement.id")=="i40-phase"
        page.keyboard.press("ArrowDown")
        page.keyboard.press("Tab")
        result=page.get_by_role("status").filter(has_text="Eligible under")
        assert result.count()==1
        assert page.evaluate("document.activeElement.id")=="i40-load"
        page.keyboard.press("ArrowDown")
        page.keyboard.press("Tab")
        assert page.locator("#i40-result").inner_text().startswith("Blocked: wide")
        assert page.evaluate("document.activeElement.id")=="i40-dir"
        count=0
        for phase,expected in states.items():
            for i, load in enumerate(("standard","wide","unknown")):
                for direction in ("east","west"):
                    page.locator("#i40-phase").select_option(phase)
                    page.locator("#i40-load").select_option(load)
                    page.locator("#i40-dir").select_option(direction)
                    assert page.locator("#i40-result").inner_text().startswith(expected[i])
                    count+=1
        page.get_by_text("Primary source notices",exact=True).focus()
        page.keyboard.press("Enter")
        assert page.locator("#i40-case details").get_attribute("open") is not None
        assert page.locator("#i40-case details a").count()==3
        page.keyboard.press("Enter")
        page.locator("#i40-phase").select_option("restricted")
        page.locator("#i40-load").select_option("standard")
        assert page.locator("#i40-case").evaluate("(el) => el.scrollWidth <= el.clientWidth")
        assert page.evaluate("document.documentElement.scrollWidth === innerWidth")
        capture=out/f"i40-{width}.png"
        page.locator("#i40-case").screenshot(path=str(capture),animations="disabled")
        assert not requests and not errors
        record["viewports"].append({"width":width,"height":height,"fixture_rows":count,"keyboard_navigation":True,"page_errors":len(errors),"http_attempts":len(requests),"panel_has_no_overflow":True,"screenshot_sha256":digest(capture)})
        context.close()
    browser.close()
(out/"browser-verification.json").write_text(json.dumps(record,indent=2,sort_keys=True)+"\n")
