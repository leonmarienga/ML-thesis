"""Capture reviewer-visible text from the verified archive, not embedded trace JSON."""
from hashlib import sha256, file_digest
from importlib.metadata import version
import json
from pathlib import Path
from sys import argv
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from playwright.sync_api import sync_playwright

archive, browser = map(Path, argv[1:])
with archive.open("rb") as stream:
    assert file_digest(stream, "sha256").hexdigest() == "6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f", "unexpected sealed archive"
with browser.open("rb") as stream:
    assert file_digest(stream, "sha256").hexdigest() == "1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af"
rows=[]
with ZipFile(archive) as z, TemporaryDirectory() as tmp, sync_playwright() as p:
    for name in ("START_HERE.html", "prototype-rq5.html"):
        (Path(tmp)/name).write_bytes(z.read(name))
    launch_path=(Path(tmp)/"START_HERE.html").as_uri()
    b=p.chromium.launch(executable_path=str(browser.resolve()),args=["--disable-gpu"])
    browser_version=b.version
    for width,height in ((1180,900),(390,844)):
        context=b.new_context(viewport={"width":width,"height":height},offline=True)
        errors,network=[],[]
        page=context.new_page()
        page.on("pageerror",lambda err: errors.append(str(err)))
        page.on("request",lambda req: network.append(req.url) if req.url.startswith(("http:","https:")) else None)
        page.goto(launch_path)
        link=page.get_by_role("link",name="Fictional dispatch trace", exact=True)
        link.focus()
        page.keyboard.press("Enter")
        page.wait_for_url("**/prototype-rq5.html")
        assert "not participants" in page.locator(".lead").inner_text()
        arm, advance, reset, toggle = [page.locator(id_) for id_ in ("#arm","#advance","#reset","#audit-toggle")]
        evidence=page.locator("#timeline section").first
        for tag in ("assisted","unaided","automated"):
            arm.select_option(tag)
            assert not toggle.is_visible()
            assert page.locator("#timeline section").count()==1
            evidence.locator("summary").click()
            fingerprint=evidence.locator("code").inner_text()
            headings=[]
            while advance.is_enabled():
                advance.click()
                headings=page.locator("#timeline h2").all_inner_texts()
                assert len(headings)<=5
                assert toggle.is_visible() == ("Selected dispatch (simulated only)" in headings)
            assert "Selected dispatch (simulated only)" == headings[-1]
            assert ("Optimizer recommendation" in headings) == (tag!="unaided")
            if tag=="assisted":
                assert headings[1:4]==["Scripted initial commitment", "Optimizer recommendation", "Scripted override reason"]
            assert not page.locator("#audit").is_visible()
            toggle.click()
            exclusions=page.locator("#audit li").all_inner_texts()
            final=page.locator("#timeline section").last
            rows.append(dict(width=width,arm=tag,fingerprint=fingerprint,headings=headings,
                case=evidence.locator("li").all_inner_texts(),stock=evidence.locator("p").nth(2).inner_text(),
                shipments=final.locator("li").all_inner_texts(),
                shown_score=final.locator("p").first.inner_text(),exclusions=exclusions))
            reset.click()
            assert not page.locator("#audit").is_visible()
            assert page.locator("#timeline section").count()==1
        assert not errors and not network, (errors,network)
        assert page.evaluate("document.documentElement.scrollWidth === innerWidth")
        context.close()
    b.close()
print(json.dumps(dict(playwright=version("playwright"),chromium=browser_version,rows=rows),indent=2,sort_keys=True))
