"""Open both exact HTML versions, exercise all controls and verify local downloads."""
from copy import deepcopy
from hashlib import file_digest
import json
from pathlib import Path
from sys import argv
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
from check import verify

base, revised, browser, example=map(Path,argv[1:])
with browser.open("rb") as f:
    assert file_digest(f,"sha256").hexdigest()=="1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af"
physical_options=("ab","detour","da","report")
cases=((0,0,0,3),(1,0,0,3),(1,0,1,3),(1,2,1,4))
seen = {}
with TemporaryDirectory() as tmp, sync_playwright() as p:
    b=p.chromium.launch(executable_path=str(browser.resolve()),args=["--disable-gpu"])
    for width,height in ((1180,900),(390,844)):
        context=b.new_context(viewport={"width":width,"height":height},offline=True,accept_downloads=True)
        page=context.new_page();errors=[];outgoing=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("request",lambda r:outgoing.append(r.url) if r.url.startswith(("https:","http:")) else None)
        page.goto(base.resolve().as_uri())
        baseline=page.locator("#cards").inner_text()
        prior_default=page.locator("#visibility").inner_text()
        legacy_source=json.loads(page.locator("#data").text_content())
        page.goto(revised.resolve().as_uri())
        assert baseline==page.locator("#cards").inner_text() and prior_default==page.locator("#visibility").inner_text()
        for ab in range(2):
            for det in range(3):
                for da in range(2):
                    for report in range(5):
                        for f,k in zip(physical_options,(ab,det,da,report),strict=True):
                            page.locator("#"+f).select_option(index=k)
                        n=((ab*3+det)*2+da)*5+report+1
                        assert page.locator("#scenario").inner_text()==f"Case {n} of 60"
                        payload=page.evaluate("exportCase(selected())")
                        score=verify(payload)
                        assert score==legacy_source[(n-1)*4:n*4]
                        assert page.locator("#cards .count").all_inner_texts()==[f"{r['delivered'][1]} of 3 crates for B on time" for r in score]
                        if n in seen:assert payload==seen[n]
                        seen[n]=payload
        for encoded in cases:
            for f,k in zip(physical_options,encoded,strict=True):
                page.locator("#"+f).select_option(index=k)
            n=page.evaluate("selected()+1")
            button=page.get_by_role("button",name="Export replayable scenario (JSON)")
            button.focus()
            with page.expect_download() as d:page.keyboard.press("Enter")
            download=d.value
            target=Path(tmp)/download.suggested_filename
            assert target.name==f"rq4-receipt-clock-v2-case-{n}.json"
            download.save_as(target)
            raw=target.read_bytes()
            payload=json.loads(raw)
            verify(payload)
            assert payload==seen[n] and page.locator("#export-status").inner_text()==f"Export created for case {n}."
            if width==390 and n==34:example.write_bytes(raw)
        assert not errors and not outgoing
        assert page.evaluate("document.documentElement.scrollWidth === innerWidth")
        context.close()
    print(f"Chromium {b.version}: 120 case/viewport payloads, 480 legacy policy rows, 8 real downloads.")
    b.close()

def rejects(fn):
    bad=deepcopy(seen[34]);fn(bad)
    try:verify(bad)
    except ValueError:return
    raise AssertionError("changed export was accepted")

for alter in (
    lambda b:b["model"]["demand"].update(B=3),
    lambda b:b.update(admissible_report_at_decision="closed"),
    lambda b:b.update(case_number=39),
    lambda b:b["rows"][0]["delivered"].__setitem__(1,99),
    lambda b:b["rows"][0]["legs"][0][0].__setitem__(2,999),
    lambda b:b.update(diagnostic_rule_not_admissible="receipt")
):rejects(alter)
print("Six inconsistent exports refused: denominator, receipt clock, case identity, score, leg timing and diagnostic label.")
