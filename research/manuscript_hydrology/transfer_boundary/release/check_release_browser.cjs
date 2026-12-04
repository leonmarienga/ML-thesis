// Browser smoke test for the single-file offline manuscript.
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright-core');

(async () => {
  const html = pathToFileURL(process.argv[2]).href;
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium',
    headless: true, args: ['--no-sandbox']});
  try {
    const tested = [];
    for (const width of [1180, 390, 320]) {
      const page = await browser.newPage({viewport: {width, height: 850}, offline: true});
      const blocked = [], errors = [];
      await page.route(/^https?:/, route => {
        blocked.push(route.request().url()); return route.abort();
      });
      page.on('pageerror', e => errors.push(String(e)));
      await page.goto(html, {waitUntil: 'load'});
      const layout = await page.evaluate(async () => {
        const images = [...document.images];
        await Promise.all(images.map(x => x.decode()));
        const allLinks = [...document.querySelectorAll('a[href^="#"]')];
        return {
          figures: images.length,
          svg: images.filter(x => x.src.startsWith('data:image/svg+xml')).length,
          png: images.filter(x => x.src.startsWith('data:image/png')).length,
          visibleBounds: images.every(x => x.naturalWidth > 0 &&
            x.getBoundingClientRect().left >= 0 && x.getBoundingClientRect().right <= innerWidth + 1),
          math: document.querySelectorAll('math').length,
          tables: document.querySelectorAll('table').length,
          chapters: document.querySelectorAll('h2[id^="chapter-"]').length,
          links: allLinks.length,
          resolved: allLinks.every(a => document.getElementById(decodeURIComponent(a.hash.slice(1)))),
          overflow: document.documentElement.scrollWidth > innerWidth + 1,
          r1: [...document.querySelectorAll('table')].at(-1).rows.length,
          scripts: document.scripts.length,
        };
      });
      assert.deepEqual([layout.figures,layout.svg,layout.png,layout.tables,layout.chapters,layout.links,layout.r1,layout.scripts],
        [11,9,2,29,6,28,5,0]);
      assert.ok(layout.resolved && layout.visibleBounds && !layout.overflow && layout.math === 121, JSON.stringify({width,...layout}));
      await page.locator('a[href="#appendix-r-episode-integrity-transfer-sensitivity-and-scripted-evaluation"]').focus();
      await page.keyboard.press('Enter');
      assert.equal(new URL(page.url()).hash, '#appendix-r-episode-integrity-transfer-sensitivity-and-scripted-evaluation');
      assert.deepEqual(blocked, []);
      assert.deepEqual(errors, []);
      tested.push({width,...layout, externalRequests:blocked.length, browserErrors:errors.length});
      if (process.env.SCREENSHOT_PREFIX) {
        await page.screenshot({path:process.env.SCREENSHOT_PREFIX + width + '.png'});
      }
      await page.close();
    }
    console.log(JSON.stringify({browser:browser.version(),tested}, null, 2));
  } finally {
    await browser.close();
  }
})().catch(e => {console.error(e); process.exitCode=1;});
