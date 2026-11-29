const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright");

async function main() {
  const browser = await chromium.launch({
    ...(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH} : {}),
    headless:true,args:["--no-sandbox"]
  });
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({viewport:{width,height:900},offline:true});
      const errors = [], remote = [];
      page.on("pageerror",e=>errors.push(e.message));
      page.on("console",m=>{if(m.type()==="error") errors.push(m.text())});
      page.on("request",req=>{if(/^https?:/.test(req.url())) remote.push(req.url())});
      await page.goto(pathToFileURL(resolve(process.argv[2] ?? "viewer.html")).href);
      const content = id => page.locator("#"+id).textContent();
      assert.match(await content("sample"), /48 matched synthetic/);
      assert.match(await content("contrast"), /−12\.82 pp; reported-request floor \+0\.35 pp/);
      assert.match(await content("bootstrap"), /−15\.35 to −10\.33/);
      assert.match(await content("reversals"), /108 \/ 2,160.*0 \/ 2,160/);
      const expected = ["40.30%","40.30%","48.14%","48.41%","38.21%","50.95%","45.25%","45.61%","25.39%","51.30%","45.48%","41.70%"];
      assert.deepEqual(await page.locator("dd").allTextContents(), expected);
      for (const id of ["policy","severity","regime"]) {
        await page.keyboard.press("Tab");
        assert.equal(await page.evaluate(()=>document.activeElement.id), id);
      }
      await page.keyboard.press("ArrowDown");
      assert.match(await content("sample"), /15 matched synthetic/);
      assert.match(await content("contrast"), /−22\.46 pp/);
      assert.equal(await content("bootstrap"), "");
      for (const roads of ["all","normal","delay","closure"]) {
        await page.selectOption("#regime",roads);
        for (const loss of ["0.1","0.25","0.4"]) {
          await page.selectOption("#severity",loss);
          for (const item of await page.locator("#policy option").evaluateAll(xs=>xs.map(x=>x.value))) {
            await page.selectOption("#policy",item);
            assert.equal(await page.locator("article").count(),3);
            assert.ok((await page.locator("dd").allTextContents()).every(x=>/^\d{1,3}\.\d\d%$/.test(x)));
            assert.match(await content("reversals"), /Strict reversals/);
            assert.equal(Boolean(await content("bootstrap")),roads==="all" && loss==="0.25" && item==="maxmin:0");
          }
        }
      }
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth), width);
      assert.deepEqual(errors,[]);
      assert.deepEqual(remote,[]);
      console.log("PASS",browser.version(),width,"120 states, no overflow, keyboard controls, no network or page errors");
      await page.close();
    }
  } finally {await browser.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
