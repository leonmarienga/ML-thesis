const assert = require("node:assert/strict");
const {pathToFileURL} = require("node:url");
const path = require("node:path");
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || "playwright-core");
const demos = {
  "viewer-i40.html": "Disaster relief decision support",
  "viewer-joint-reserve.html": "Reserve Placement Lab",
  "viewer-joplin-evidence.html": "Which warning was for this storm?",
  "viewer-route-dependence.html": "When both relief routes need to open",
  "viewer-service-thresholds.html": "Minimum delivery is not full delivery",
  "prototype-rq5.html": "Fictional dispatch trace"
};
(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH, headless: true});
  const checks = [];
  try {
    for (const [file, h1] of Object.entries(demos)) {
      for (const width of [1180, 390]) {
        const page = await browser.newPage({viewport: {width,height:800},offline:true});
        const errors = [], requests = [];
        page.on("request", req => { if (/^https?:/i.test(req.url())) requests.push(req.url()); });
        page.on("pageerror", e => errors.push(String(e)));
        await page.goto(pathToFileURL(path.resolve(process.argv[2],file)).href);
        await page.getByRole("heading", {level:1,name:h1,exact:true}).waitFor();
        await page.evaluate(() => Promise.all([...document.images].map(x=>x.decode())));
        assert.deepEqual([requests, errors], [[], []], file);
        checks.push({file,width,h1,remote_requests:requests.length,errors:errors.length});
        await page.close();
      }
    }
  } finally { await browser.close(); }
  console.log(JSON.stringify(checks,null,2));
})().catch(e => { console.error(e); process.exitCode=1; });
