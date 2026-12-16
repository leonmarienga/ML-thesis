"""Exercise the actual generated local HTML and its JSON downloads."""
import hashlib
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parent
fixture=Path(sys.argv[1]).read_bytes()
doc=Path(sys.argv[2]).resolve()
data=json.loads(fixture)["cells"]
cells=exports=metrics=0
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get("THESIS_CHROMIUM"),args=["--no-sandbox"])
    for width,height in [(1280,850),(360,740)]:
        context=browser.new_context(viewport={"width":width,"height":height},offline=True,accept_downloads=True)
        page=context.new_page()
        remote=[]; errors=[]
        page.on("request",lambda r: remote.append(r.url) if r.url.startswith(("http:","https:")) else None)
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(doc.as_uri())
        assert page.get_by_label("Handling slots available").input_value()=="8"
        assert page.get_by_label("Extra handling slots per kit").input_value()=="1"
        page.get_by_label("Handling slots available").focus()
        page.keyboard.press("ArrowDown")
        assert page.get_by_label("Handling slots available").input_value()=="9"
        for key,expected in data.items():
            budget,overhead=key.split(":")
            page.get_by_label("Handling slots available").select_option(budget)
            page.get_by_label("Extra handling slots per kit").select_option(overhead)
            assert page.get_by_role("status").inner_text()==f"{budget} handling slots, {overhead} extra per kit. {expected['fits']} feasible plans."
            for arm in ["baseline","guarantee","possible"]:
                for name in ["units","minimum_zone_units","guaranteed_minimum_pairs","possible_minimum_pairs","handling"]:
                    exact=str(expected[arm][name])+(" of 4 households" if name.endswith("_pairs") else "")
                    assert page.locator(f"#{arm} [data-metric='{name}']").inner_text()==exact
                    metrics+=1
            assert page.locator("#frontier li").all_inner_texts()==[f"{x} items; {y} of 4 households guaranteed both items in the less-served zone." for x,y in expected["frontier"]]
            with page.expect_download() as got:
                page.get_by_role("button",name="Download comparison data").click()
            d=got.value
            assert d.suggested_filename==f"paired-service-{budget}-{overhead}.json"
            receipt=json.loads(d.path().read_bytes())
            assert receipt=={"schema":"paired-household-service-v1","scope":"fictional_tabletop_no_field_or_participant_evidence",
              "fixture":{"revision":"ceaa6be61a934680defa45e34a59b2d2849868bd","sha256":hashlib.sha256(fixture).hexdigest()},
              "scenario":{"budget":int(budget),"overhead":int(overhead),"households_per_zone":[4,4],"stock":{"item_a":4,"item_b":4},
               "plan_fields":["kits","loose_a","loose_b"],"pair_metric":"minimum across both positive-demand zones"},"comparison":expected}
            assert page.locator("body").evaluate("(el) => el.scrollWidth <= window.innerWidth")
            cells+=1;exports+=1
        assert not remote and not errors,(remote,errors)
        page.locator("#budget").evaluate("(e)=>{e.value='99';e.dispatchEvent(new Event('change'))}")
        assert page.get_by_role("button",name="Download comparison data").is_disabled()
        assert page.get_by_role("status").inner_text()=="This combination is not in the pinned fixture."
        context.close()
    browser.close()
print(f"Offline Chromium: {cells} views, {metrics} displayed metrics, {exports} real JSON downloads, 2 invalid-state refusals; no remote requests.")
