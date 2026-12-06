"use strict";
const assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url");
const {admitted}=require("./gate.js");
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||"/opt/codex/cua_node/lib/node_modules/playwright-core");

function unit() {
  const t="2000-02-29T12:00:00Z", later="2000-02-29T12:01:00Z", ctx="fictional-training-card";
  const receipt={utc:t,context:ctx,verified:true,provenance:"Fictional dispatch log row 7"};
  const fixtures=[
    [{receipt},t,ctx,true], [{receipt},later,ctx,true],
    [{receipt},"2000-02-29T11:59:00Z",ctx,false],
    [{receipt},t,"another decision-maker",false], [{receipt},t,"",false],
    [{authored:t},t,ctx,false], [{document_date:"2000-02-29"},t,ctx,false],
    [{receipt:{...receipt,provenance:" "}},t,ctx,false],
    [{receipt:{...receipt,verified:false}},t,ctx,false],
    [{receipt:{...receipt,utc:"2000-02-30T12:00:00Z"}},"2000-03-03T12:00:00Z",ctx,false],
    [{receipt}, "2000-02-30T12:00:00Z",ctx,false], [{receipt}, "2000-02-29T13:00:00+01:00",ctx,false],
  ];
  for(const [item,cutoff,context,expected] of fixtures) assert.equal(admitted(item,cutoff,context),expected);
  return fixtures.length;
}
(async()=>{
  const counts={gateFixtures:unit(),strictStates:0,archiveStates:0,externalRequests:0,errors:0};
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||"../i40/browser-runtime/chromium",args:["--no-sandbox"]});
  try {
  for(const width of [320,390,1180]) {
    const page=await browser.newPage({viewport:{width,height:850},offline:true});
    page.on("request",r=>{if(/^https?:/.test(r.url()))counts.externalRequests++});
    page.on("pageerror",()=>counts.errors++);
    await page.goto(pathToFileURL(process.argv[2]).href);
    await page.keyboard.press("Tab");
    assert.equal(await page.evaluate(()=>document.activeElement.id),"case");
    const mode=page.locator("#mode"), dt=page.locator("#cutoff");
    const cards=page.locator("#records article"), finding=page.locator("#finding");
    for(const [k,n] of [["nashville",3],["nyando",15]]) {
      await page.locator("#case").selectOption(k);
      assert.equal(await dt.locator("option").count(),5);
      for(let index=0;index<5;index++) {
        await dt.selectOption({index});
        await mode.selectOption("strict");
        assert.equal(await cards.count(),0);
        assert.equal(await finding.textContent(),"0 records proven available by cutoff");
        assert(!(await page.locator("main").innerText()).match(/499,977|15534|15,534|41\.9 ft|40\.55 ft/));
        counts.strictStates++;
        await mode.selectOption("archive");
        assert.equal(await cards.count(),n);
        assert.equal(await cards.locator("a").count(),n);
        assert(await cards.locator("a").evaluateAll(items=>items.every(a=>a.href.startsWith("https://"))));
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        if(k==="nashville") {
          assert.equal(await cards.filter({hasText:"Authored by cutoff; receipt not verified."}).count(),[0,1,1,2,2][index]);
          assert.equal(await cards.locator("details").count(),2);
          assert.match(await cards.last().innerText(),/241 approved samples.*40\.03 ft/);
          assert.match(await cards.last().innerText(),/40\.55 ft.*Observation time is not receipt time/);
          if(index===3) {
            await page.locator("summary").first().focus();
            await page.keyboard.press("Enter");
            assert.equal(await page.locator("details[open] code").first().textContent(),"77c55cf0dad2ee4c94d60eebd919abf23b2fb16f0bbb7c4415c9ed23ca91f3f1");
          }
        } else {
          assert.equal(await cards.filter({hasText:"Not activated. This is not a zero-dollar record."}).count(),3);
          for(const [kind, value] of [["operation_allocation","CHF 499,977"],["operation_expenditure","CHF 499,362"],["operation_closing_balance","CHF 615"],["budget_category_total","CHF 499,978"],["reported_feedback_cases","33 feedback cases"],["reported_dref_sector_reach","12,500 people"],["reported_multi_partner_sector_reach","37,032 people"]]) {
            assert.match(await page.locator('[data-kind="'+kind+'"]').innerText(),new RegExp(value));
          }
        }
        counts.archiveStates++;
      }
    }
    await page.close();
  }
  assert.equal(counts.errors+counts.externalRequests,0);
  console.log(JSON.stringify({engine:browser.version(),...counts}));
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
