const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || "playwright-core");

const tests = [
 ["Read the five research answers", "reading-copy.html#chapter-6-conclusion",
  async p => assert.match(await p.locator("#chapter-6-conclusion").innerText(), /Conclusion/)],
 ["Open the Joplin explorer", "viewer-joplin-evidence.html",
  async p => {const before=await p.locator("#clock").innerText();
    await p.locator("#cutoff").focus(); await p.keyboard.press("ArrowRight");
    assert.notEqual(await p.locator("#clock").innerText(),before);
    await p.locator("input[value=review]").check();
    assert.equal(await p.locator("#review-content").isVisible(),true);}],
 ["Open the obligation evidence panel", "viewer-i40.html#historical",
  async p => {assert.match(await p.locator("#track-a-score").innerText(),/91\.01/);
    const rows=p.locator("#interval-rows"), before=await rows.innerText();
    await p.locator("#interval-level").selectOption("80");
    assert.notEqual(await rows.innerText(),before);}],
 ["Open the benchmark results", "reading-copy.html#predictive-performance-and-provenance",
  async p => assert.equal(await p.locator("#predictive-performance-and-provenance").isVisible(),true)],
 ["Open route dependence", "viewer-route-dependence.html",
  async p => {await p.getByRole("button",{name:"Lowest",exact:true}).click();
    const slider=p.locator("#joint"), before=await slider.inputValue();
    await p.getByRole("button",{name:"Independence",exact:true}).click();
    assert.notEqual(await slider.inputValue(),before);}],
 ["Open service thresholds", "viewer-service-thresholds.html",
  async p => {const result=p.locator("#cards"), before=await result.innerText();
    await p.locator("#need").selectOption("2");
    assert.notEqual(await result.innerText(),before);}],
 ["Open reserve placement", "viewer-joint-reserve.html",
  async p => {const before=await p.locator("#summary").innerText();
    await p.locator("#rule").selectOption("minimax_regret");
    assert.notEqual(await p.locator("#summary").innerText(),before);}],
 ["Open the study rehearsal", "prototype-rq5.html",
  async p => {const state=p.locator("#status"), before=await state.innerText();
    await p.locator("#advance").click(); assert.notEqual(await state.innerText(),before);
    await p.locator("#arm").selectOption("unaided"); await p.locator("#advance").click();
    await p.locator("#arm").selectOption("automated"); assert.equal(await state.isVisible(),true);}],
];

(async()=>{
 const start=pathToFileURL(resolve(process.argv[2],"index.html")).href;
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:["--no-sandbox"]});
 try {
   const results=[];
   for(const width of [1180,390,320]) {
     const p=await browser.newPage({viewport:{width,height:820}});
     const requests=[], errors=[];
     p.on("pageerror",e=>errors.push(String(e)));
     await p.route(/^https?:/,r=>{requests.push(r.request().url());return r.abort()});
     await p.goto(start);
     assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
     await p.keyboard.press("Tab");
     assert.equal(await p.evaluate(()=>document.activeElement.textContent),"Skip to walkthrough");
     await p.keyboard.press("Enter"); assert.equal(new URL(p.url()).hash,"#walkthrough");
     await p.goto(start);
     for(const [label,target,exercise] of tests) {
       const link=p.getByRole("link",{name:label,exact:true});
       assert.equal(await link.getAttribute("href"),target);
       await link.focus(); await p.keyboard.press("Enter");
       await p.waitForURL(new URL(target,start).href);
       await exercise(p);
       await p.goBack(); assert.equal(p.url(),start);
     }
     assert.deepEqual([requests,errors],[[],[]]);
     if (process.env.THESIS_QA_SCREENSHOTS) {
       await p.screenshot({path:resolve(process.env.THESIS_QA_SCREENSHOTS,`walkthrough-${width}.png`),fullPage:true});
     }
     results.push({width,launcher_no_overflow:true,skip_link:true,keyboard_round_trips:tests.length,
                   interactive_demo_exercises:6,network_requests:0,page_errors:0});
     await p.close();
   }
   const p=await browser.newPage({javaScriptEnabled:false});
   await p.goto(start);
   assert.equal(await p.getByRole("link",{name:"Open the Joplin explorer"}).isVisible(),true);
   await p.getByRole("link",{name:"Open the Joplin explorer"}).click();
   assert.equal(p.url(),new URL("viewer-joplin-evidence.html",start).href);
   await p.close();
   console.log(JSON.stringify({results,launcher_navigation_without_javascript:true},null,2));
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
