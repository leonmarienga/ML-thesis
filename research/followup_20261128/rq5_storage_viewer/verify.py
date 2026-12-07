"""Real local Chromium with exact in-process request fulfillment; no HTTP listener."""
from contextlib import closing
import io
import json
import os
from pathlib import Path
import sqlite3
import tempfile
from wsgiref.util import setup_testing_defaults

from playwright.sync_api import expect, sync_playwright
from storage import FixtureStore
from wsgi_fixture import DurableFixtureApp, PATH

ORIGIN = "https://thesis-fixture.invalid"
H, X = "fixture-H", "fixture-X"
HTML = Path(__file__).with_name("viewer.html").read_text(encoding="utf-8")

def invoke(app, body, fixture):
    env = {"REQUEST_METHOD": "POST", "PATH_INFO": PATH, "SCRIPT_NAME": "",
           "QUERY_STRING": "", "CONTENT_TYPE": "application/json",
           "CONTENT_LENGTH": str(len(body)), "wsgi.input": io.BytesIO(body),
           "thesis.fictional_fixture": fixture}
    setup_testing_defaults(env)
    result = []

    def start(status, headers):
        result.append((int(status.split()[0]), dict(headers)))
    data = b"".join(app(env, start))
    [(code, headers)] = result
    return code, headers, data

def projection(path):
    with closing(sqlite3.connect(path)) as db:
        state = {k: json.loads(result)
                 for k, result in db.execute("SELECT fixture,final FROM state")}
        receipts = list(db.execute("SELECT fixture,request_id,status FROM receipt ORDER BY 1,2"))
        assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    return state, receipts

def viewport(browser, base, width, height):
    path = base / f"{width}.sqlite"
    FixtureStore(path).seed()
    elapsed = {H: 10, X: 10}
    app = DurableFixtureApp(path, lambda key: elapsed[key])
    faults = {H: False, X: False}
    events = []
    unexplained = []
    page_errors = []

    def context(fixture, label):
        cx = browser.new_context(viewport={"width": width, "height": height}, service_workers="block")
        def intercept(route):
            request = route.request
            if request.url == ORIGIN + "/" and request.method == "GET":
                events.append((fixture, "page", "ready"))
                route.fulfill(status=200, headers={"Content-Type": "text/html; charset=utf-8",
                                                  "Cache-Control": "private, no-store"},
                              body=HTML.replace("__FICTIONAL_MODE__", label))
                return
            if request.url != ORIGIN + PATH or request.method != "POST":
                unexplained.append((request.method, request.url))
                route.abort()
                return
            assert request.headers["content-type"] == "application/json"
            assert "cookie" not in request.headers and "authorization" not in request.headers
            assert request.post_data_buffer is not None
            sent = json.loads(request.post_data_buffer)
            assert set(sent) == ({"action"} if sent["action"] == "review" else {"action", "request_id", "shipments"})
            if faults[fixture]:
                faults[fixture] = False
                events.append((fixture, "simulated_failure", sent["action"]))
                route.abort("failed")
                return
            status, headers, data = invoke(app, request.post_data_buffer, fixture)
            public = json.loads(data)
            assert headers["Cache-Control"] == "no-store, private"
            assert ("recommendation" in public) == (fixture == X and public["status"] == "review")
            events.append((fixture, "app", public["status"]))
            route.fulfill(status=status, headers=headers, body=data)
        cx.route("**/*", intercept)
        page = cx.new_page()
        page.on("pageerror", lambda error: page_errors.append(str(error)))
        page.goto(ORIGIN + "/")
        expect(page.get_by_role("heading", name="Dispatch review")).to_be_visible()
        expect(page.locator("#mode")).to_have_text("Scenario: " + label)
        assert page.evaluate("document.documentElement.scrollWidth === window.innerWidth")
        return cx, page

    def tag(page, state):
        expect(page.locator("#status")).to_have_attribute("data-state", state)

    def blank(page):
        expect(page.locator("#advice")).to_be_hidden()
        expect(page.locator("#advice")).to_have_text("")

    def act(page, action, state, *, advice=False):
        button = page.locator('button[data-action="' + action + '"]')
        button.focus()
        page.keyboard.press("Enter")
        tag(page, state)
        if advice:
            expect(page.locator("#advice")).to_be_visible()
            expect(page.locator("#advice")).to_contain_text("Zone A 1 unit; Zone B 3 units")
        else:
            blank(page)

    def no_storage(page):
        return page.evaluate("""async () => ({
            local: localStorage.length, session: sessionStorage.length,
            cookies: document.cookie, state: history.state,
            caches: (await caches.keys()).length, databases: (await indexedDB.databases()).length
        })""") == {"local": 0, "session": 0, "cookies": "", "state": None, "caches": 0, "databases": 0}

    ch, human = context(H, "unaided")
    cx, hybrid = context(X, "hybrid")
    try:
        for page in (human, hybrid):
            blank(page)
            for sel in ("#a", "#b", 'button[data-action="initial"]'):
                page.keyboard.press("Tab")
                expect(page.locator(sel)).to_be_focused()
            page.keyboard.press("Enter")
            tag(page, "initial_recorded")
            blank(page)
        elapsed.update({H: 29_999, X: 29_999})
        act(human, "review", "review_locked")
        act(hybrid, "review", "review_locked")
        elapsed.update({H: 30_000, X: 30_000})
        act(human, "review", "review")
        act(hybrid, "review", "review", advice=True)
        assert no_storage(human) and no_storage(hybrid)
        if os.environ.get("FIXTURE_SCREENSHOTS"):
            target = Path(os.environ["FIXTURE_SCREENSHOTS"])
            target.mkdir(parents=True, exist_ok=True)
            hybrid.screenshot(path=target / f"hybrid-{width}.png", full_page=True)
        faults[X] = True
        act(hybrid, "review", "fixture_unavailable")
        assert no_storage(hybrid)
        act(hybrid, "review", "review", advice=True)
        elapsed[H] = 30_001
        human.locator("#a").fill("4")
        human.locator("#b").fill("4")
        act(human, "final", "final_recorded")
        after_final = projection(path)
        elapsed[H] = 60_000
        human.reload()
        tag(human, "ready")
        blank(human)
        human.locator("#a").fill("4")
        human.locator("#b").fill("4")
        act(human, "final", "final_recorded")
        assert projection(path) == after_final
        human.locator("#a").fill("2")
        act(human, "final", "request_conflict")
        assert projection(path) == after_final
        act(human, "review", "already_closed")
        elapsed[X] = 60_000
        act(hybrid, "review", "timed_out")
        hybrid.reload()
        tag(hybrid, "ready")
        blank(hybrid)
        act(hybrid, "review", "already_closed")
        assert no_storage(human) and no_storage(hybrid)
        s, rows = projection(path)
        assert rows == [(H, "reviewer-final-v1", "final_recorded"), (H, "reviewer-initial-v1", "initial_recorded"),
                        (X, "reviewer-initial-v1", "initial_recorded")]
        assert s[H]["primary"] == [0, 1] and s[H]["feasible"] is False
        assert s[X]["primary"] is None and s[X]["status"] == "timed_out"
        assert not unexplained and not page_errors
        counts = {kind: sum(r[1] == kind for r in events) for kind in ("page", "app", "simulated_failure")}
        assert counts == {"page": 4, "app": 13, "simulated_failure": 1}, events
        return {"viewport": [width, height], "intercepted": counts, "final_receipts": 1,
                "no_persistent_browser_advice": True, "unexpected_requests": 0, "page_errors": 0}
    finally:
        ch.close()
        cx.close()

def run():
    with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH", "/usr/bin/chromium"), headless=True,
                                    args=["--disable-background-networking", "--disable-dev-shm-usage"])
        try:
            variants = [viewport(browser, Path(d), w, h) for w, h in [(1180, 850), (360, 740)]]
            return {"chromium": browser.version, "variants": variants}
        finally:
            browser.close()

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
