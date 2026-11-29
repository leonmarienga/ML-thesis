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
      assert.match(await content("reversals"), /25% reporting loss.*108 of 2,160.*0 of 2,160/);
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
      await page.selectOption("#regime","all");
      const cdp = await page.context().newCDPSession(page);
      await cdp.send("Accessibility.enable");
      async function assertRankStatus(expected, focus) {
        const {nodes} = await cdp.send("Accessibility.getFullAXTree");
        const byId = new Map(nodes.map(n=>[n.nodeId,n]));
        const properties = node => Object.fromEntries((node.properties ?? []).map(p=>[p.name,p.value.value]));
        const status = nodes.find(node=>node.role?.value==="status" && (node.childIds??[])
            .map(id=>byId.get(id)?.name?.value ?? "").join(" ").includes(expected));
        assert.ok(status, "Expected Chromium accessibility status text: "+expected);
        assert.equal(properties(status).live,"polite");
        assert.equal(properties(status).atomic,true);
        assert.equal(await page.evaluate(()=>document.activeElement.id),focus);
      }
      await page.locator("#severity").focus();
      await page.keyboard.press("ArrowDown");
      await assertRankStatus("253 of 2,160", "severity");
      assert.match(await content("reversals"), /48 simulated worlds, 40% reporting loss/);
      await page.locator("#regime").focus();
      await page.keyboard.press("End");
      await assertRankStatus("24 of 675", "regime");
      assert.match(await content("reversals"), /Stage-2 closure, 15 simulated worlds, 40% reporting loss/);
      assert.equal(await content("bootstrap"),"");
      await page.evaluate(()=>{
        window.rankMutations=0;
        new MutationObserver(()=>window.rankMutations++).observe(document.querySelector("#reversals"),{childList:true});
      });
      await page.locator("#policy").focus();
      await page.keyboard.press("ArrowDown");
      await assertRankStatus("24 of 675", "policy");
      assert.equal(await page.evaluate(()=>window.rankMutations),0);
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
      console.log("PASS",browser.version(),width,"120 states, no overflow, keyboard controls, polite atomic rank status in AX tree, unchanged on policy switch, no network or page errors");
      await page.close();
    }
  } finally {await browser.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
