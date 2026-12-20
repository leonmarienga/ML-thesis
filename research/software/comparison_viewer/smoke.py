"""Build and exercise the offline file with a separate test browser."""
import json
from pathlib import Path
import subprocess
import tempfile
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    target = Path(d) / "Viewer.html"
    subprocess.run(["node", str(ROOT / "build.mjs"), str(target)], check=True)
    assert target.read_bytes() == (ROOT / "Viewer.html").read_bytes()
    rez = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        for width in [360, 1280]:
            ctx = browser.new_context(offline=True, viewport={"width": width, "height": 870})
            tab = ctx.new_page()
            errors, requests = [], []
            tab.on("pageerror", lambda exc: errors.append(str(exc)))
            tab.on("request", lambda req: requests.append(req.url))
            tab.goto(target.as_uri())
            def text(arm):
                return tab.locator(f'[data-arm="{arm}"]').inner_text()
            assert "91.01% (830/912)" in tab.locator("#historicalValue").inner_text()
            assert "46.01%" in text("timing:fixed_metadata_purged_forward")
            assert "64.10%" in text("timing:T72_action_proxy")
            tab.select_option("#metric", "band6_recall")
            assert "1/3" in text("timing:fixed_metadata_purged_forward")
            assert "0/3" in text("timing:T72_action_proxy")
            assert tab.locator("#goalValue").inner_text() == "80%"
            tab.locator("#goal").focus()
            tab.keyboard.press("ArrowLeft")
            assert tab.locator("#goalValue").inner_text() == "79%"
            assert all("79%" in s for s in tab.locator(".goal").evaluate_all("nodes=>nodes.map(n=>n.style.left)"))
            tab.select_option("#panel", "quota")
            assert "11/13" in text("quota:fixed_metadata_purged_forward")
            assert "13/13" in text("quota:T72_action_proxy")
            assert all("Alerts reviewed: 40" in card for card in tab.locator(".card").all_inner_texts())
            tab.select_option("#panel", "argmax")
            assert "10/13" in text("timing:fixed_metadata_purged_forward")
            assert "Alerts reviewed: 45" in text("timing:fixed_metadata_purged_forward")
            assert "9/13" in text("timing:T72_action_proxy")
            assert "Alerts reviewed: 23" in text("timing:T72_action_proxy")
            tab.select_option("#panel", "dollars")
            assert "Matched historical ranking" in tab.locator("#meaning").inner_text()
            cards = tab.locator(".card").all_inner_texts()
            assert "$19,508,000" in cards[0] and "$88,095,000" in cards[-1]
            tab.select_option("#metric", "r2")
            assert "No verified comparison" in tab.locator("#meaning").inner_text()
            assert tab.locator(".missing").count() == 8
            tab.select_option("#panel", "dollaralerts")
            tab.select_option("#metric", "alert50_precision")
            assert "Not available" in text("band-count:6")
            assert "Alerts reviewed: 0" in text("band-count:6")
            tab.select_option("#panel", "ablation")
            assert tab.locator(".card").count() == 2
            assert "historical:track-a" not in tab.locator("#rows").inner_html()
            verified_before = tab.locator("#rows").inner_html()
            tab.locator("#csvFile").set_input_files(ROOT / "fixtures" / "aggregate-demo.csv")
            tab.get_by_text("Previewed 2 unverified aggregate rows. No ranking.", exact=True).wait_for()
            assert "Illustrative, North" in tab.locator("#csvRows").inner_text()
            assert tab.locator("#rows").inner_html() == verified_before
            tab.locator("#csvFile").set_input_files({"name":"bad.csv","mimeType":"text/csv","buffer":b"bad header"})
            tab.get_by_text("Preview cleared.", exact=False).wait_for()
            assert tab.locator("#csvRows article").count() == 0
            tab.locator("#csvFile").set_input_files(ROOT / "fixtures" / "aggregate-demo.csv")
            tab.get_by_text("Previewed 2 unverified aggregate rows. No ranking.", exact=True).wait_for()
            tab.locator("#csvClear").focus()
            tab.keyboard.press("Enter")
            assert tab.locator("#csvStatus").inner_text() == "No preview loaded."
            assert tab.locator("#csvRows article").count() == 0
            overflow = []
            for pane in ["class","quota","argmax","dollars","dollaralerts","ablation"]:
                tab.select_option("#panel",pane)
                if tab.evaluate("document.documentElement.scrollWidth > innerWidth"):
                    overflow.append(pane)
            assert not overflow and not errors
            assert len(requests)==1 and requests[0]==target.as_uri()
            rez.append({"width":width,"cases":"classification, band, goal keyboard, quota, argmax, dollar ranking, missing, ablation, local import, invalid reset, keyboard clear, all views no overflow","externalRequests":0,"pageErrors":0})
            ctx.close()
        browser.close()
    print(json.dumps(rez, indent=2))
