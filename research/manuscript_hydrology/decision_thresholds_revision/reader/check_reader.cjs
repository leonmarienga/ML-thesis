const assert = require("node:assert/strict");
const {pathToFileURL} = require("node:url");
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || "playwright-core");

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH, headless: true});
  const checks = [];
  try {
    for (const width of [1180, 390, 320]) {
      const page = await browser.newPage({viewport: {width, height: 800}, offline: true});
      const requests = [], errors = [];
      page.on("request", req => { if (/^https?:/i.test(req.url())) requests.push(req.url()); });
      page.on("pageerror", e => errors.push(String(e)));
      await page.goto(pathToFileURL(process.argv[2]).href);
      await page.evaluate(() => Promise.all([...document.images].map(x => x.decode())));
      assert.match(await page.title(), /Evidence thresholds revision/);
      assert.deepEqual(await page.evaluate(() => ({
        figures: document.images.length, tables: document.querySelectorAll("table").length,
        math: document.querySelectorAll("math").length, internal: document.querySelectorAll("a[href^='#']").length,
        widthOK: document.documentElement.scrollWidth <= innerWidth,
      })), {figures: 11, tables: 35, math: 132, internal: 32, widthOK: true});
      await page.getByRole("heading", {name: /4\.22 Source identity/}).waitFor();
      await page.getByRole("heading", {name: /3\.22 Observation identity/}).waitFor();
      await page.getByRole("heading", {name: /5\.15 Evidence requirements/}).waitFor();
      const table = page.getByRole("table", {name: /Table T24.*Exact fictional/i});
      await table.focus();
      assert.equal(await table.evaluate(e => document.activeElement === e), true);
      const scrollable = await table.evaluate(e => e.scrollWidth > e.clientWidth);
      let keyboardScroll = false;
      if (scrollable) {
        await page.keyboard.press("ArrowRight");
        await page.waitForFunction(() => document.querySelector("#t24-comparison").scrollLeft > 0);
        keyboardScroll = true;
      }
      assert.equal(await table.getByRole("cell", {name: "48.32%", exact: true}).count(), 1);
      const appendix = page.getByRole("link", {name: "Appendix V Timing and causal stock safeguards", exact: true});
      await appendix.focus();
      await page.keyboard.press("Enter");
      assert.equal(new URL(page.url()).hash, "#appendix-v-timing-and-causal-stock-safeguards");
      assert.equal(await page.getByRole("heading", {name: "Appendix V Timing and causal stock safeguards", exact: true}).count(), 1);
      assert.equal(await page.getByRole("link", {name: /OIG_06-32_Mar06/}).count(), 1);
      assert.deepEqual([requests, errors], [[], []]);
      checks.push({width, table_focused: true, table_has_horizontal_scroll: scrollable,
        keyboard_table_scroll: keyboardScroll, appendix_keyboard: true,
        images_decoded: 11, reader_width_ok: true, remote_attempts: requests.length, page_errors: errors.length});
      await page.close();
    }
  } finally { await browser.close(); }
  console.log(JSON.stringify(checks, null, 2));
})().catch(e => { console.error(e); process.exitCode = 1; });
