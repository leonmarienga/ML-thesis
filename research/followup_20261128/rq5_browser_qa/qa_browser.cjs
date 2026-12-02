"use strict";

const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const {pathToFileURL} = require("node:url");

const modules = process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES;
const lib = name => require(modules ? path.join(modules, name) : name);
const {chromium} = lib("playwright");
const sha = b => crypto.createHash("sha256").update(b).digest("hex");
const HTML = "bfd2f713327a21bfea61bcd73fe15b2bd464f1f55aadc317041ff0c926d4fa34";
const CHROME = "1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af";
const BLOB = "a094674d0053109fbbbc61ebb27a694764dd5a6e";
const SRC = "a3707968e2bd720dc1413bcab12b813608a7ddb9";
const BRANCH_AT_QA = "0e841ffaa3eecf5b6fdbab77be45b629cc68fdbd";
const CASE_DIGEST = "646b8f4b81a3ae6ebf54500d8cbfc28ed3690b219b1e731c4ccb6e66862d1b73";
const resultPlan = {
  assisted:{vector:[2,4,0],amount:"5", phase:"5 of 5"},
  unaided:{vector:[3,2,0],amount:"9/2", phase:"2 of 2"},
  automated:{vector:[3,3,0],amount:"21/4",phase:"3 of 3"}
};
const zones = ["East bank","Shelter hill","Island"];

async function main() {
  assert.equal(process.argv.length,5,"Usage: node qa_browser.cjs PINNED_INDEX.html PINNED_CHROMIUM NEW_OUTPUT_DIR");
  const [html,exe,out] = process.argv.slice(2).map(f=>path.resolve(f));
  const appBytes = fs.readFileSync(html);
  assert.equal(sha(appBytes),HTML);
  assert.equal(crypto.createHash("sha1").update(Buffer.from("blob "+appBytes.length+"\0")).update(appBytes).digest("hex"),BLOB);
  assert.equal(sha(fs.readFileSync(exe)),CHROME);
  assert(!fs.existsSync(out),"Use a new output path");
  fs.mkdirSync(out);
  const browser = await chromium.launch({executablePath:exe,args:["--disable-gpu"]});
  const summaries=[];
  try {
    assert.equal(browser.version(),"158.0.8127.0");
    for(const [width,height] of [[1180,900],[390,844],[320,760]]) {
      const context=await browser.newContext({viewport:{width,height},offline:true,serviceWorkers:"block"});
      const errors=[], http=[], blocked=[], leaks=[];
      await context.route(/^https?:\/\//i,r=>{blocked.push(r.request().url());return r.abort();});
      const page=await context.newPage();
      page.on("pageerror",e=>errors.push(e.message));
      page.on("request",r=>{if(/^https?:\/\//i.test(r.url()))http.push(r.url());});
      page.on("websocket",s=>leaks.push(s.url()));
      await page.goto(pathToFileURL(html).href,{waitUntil:"load"});
      const arm=page.getByRole("combobox",{name:"Replay arm",exact:true});
      const next=page.getByRole("button",{name:"Next phase",exact:true});
      const reset=page.getByRole("button",{name:"Restart arm",exact:true});
      const status=page.getByRole("status");
      const timeline=page.locator("#timeline");
      const headlines=()=>timeline.getByRole("heading",{level:2}).allTextContents();
      const active=()=>page.evaluate(()=>document.activeElement.id);
      const layout=[];
      async function noOverflow(label){
        const sizes = await page.evaluate(()=>({
          viewport:innerWidth, doc:document.documentElement.scrollWidth, main:document.querySelector("main").scrollWidth, mainClient:document.querySelector("main").clientWidth,
          widestPanel:[...document.querySelectorAll("section, aside")].filter(el=>!el.hidden)
                    .reduce((over,el)=>Math.max(over,el.scrollWidth-el.clientWidth),0)
        }));
        assert.equal(sizes.viewport,width,label);
        assert.equal(sizes.doc,width,label);
        assert.equal(sizes.main,sizes.mainClient,label);
        assert(sizes.main <= width,label);
        assert.equal(sizes.widestPanel,0,label);
        layout.push(label);
      }
      const tab=async()=>page.keyboard.press("Tab");
      async function reach(id) {
        for(let i=0;i<12&&await active()!==id;i++) await tab();
        assert.equal(await active(),id,"Could not reach a labeled keyboard target");
      }
      const press=key=>page.keyboard.press(key);
      const phase=async n=>assert.match(await status.innerText(),new RegExp(n+"$"));
      const auditButton=page.locator("#audit-toggle"), audit=page.locator("#audit");
      assert.equal(await arm.count(),1);
      assert.equal(await reset.count(),1);
      assert.equal(await page.locator("input,textarea,form,[contenteditable]").count(),0);
      assert.match(await page.locator(".lead").innerText(),/not participants, a trained model, field evidence or live dispatch/);
      assert.match(await page.locator(".corner").innerText(),/not participant blinding or a production event log/);
      assert.equal(await page.getByRole("heading",{level:1,name:"Fictional dispatch trace",exact:true}).count(),1);
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff"]);
      assert.match(await timeline.innerText(),/2030-01-15T12:00:00Z/);
      assert(await auditButton.isHidden() && await audit.isHidden());
      await noOverflow("initial");
      await tab(); assert.equal(await active(),"arm");
      await tab(); assert.equal(await active(),"advance");
      await phase("1 of 5");
      await press("Enter");
      await phase("2 of 5");
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff","Scripted initial commitment"]);
      assert(await auditButton.isHidden());
      await press("Space");
      await phase("3 of 5");
      assert.match(await timeline.innerText(),/Bounded exact search; not a trained AI model/);
      assert.equal((await headlines()).at(-1),"Optimizer recommendation");
      assert.deepEqual(await timeline.locator("section").last().locator("li").allTextContents(),
                       zones.map((z,i)=>z+": "+resultPlan.automated.vector[i]+" kits shipped"));
      await press("Enter"); await phase("4 of 5");
      assert.equal((await headlines()).at(-1),"Scripted override reason");
      assert.match(await timeline.innerText(),/fictional preference, not new route evidence or an observed human decision/);
      await press("Enter"); await phase("5 of 5");
      assert(await next.isDisabled() && await auditButton.isVisible() && await audit.isHidden());
      assert.equal(await auditButton.getAttribute("aria-controls"),"audit");
      assert.equal(await auditButton.getAttribute("aria-expanded"),"false");
      async function baseline(key) {
        const expected=resultPlan[key], last=timeline.locator("section").last();
        await phase(expected.phase);
        assert.deepEqual(await last.locator("li").allTextContents(),zones.map((z,i)=>z+": "+expected.vector[i]+" kits shipped"));
        assert.match(await last.innerText(),/Feasibility: passes • Minimum coverage: 0/);
        assert((await last.innerText()).includes("Weighted service units delivered: "+expected.amount));
        assert.match(await last.innerText(),/including fictional Island closure/);
      }
      await baseline("assisted");
      await noOverflow("assisted final and audit closed");
      await reach("audit-toggle");
      await press("Enter");
      assert.equal(await auditButton.getAttribute("aria-expanded"),"true");
      assert(await page.getByRole("complementary",{name:"Excluded evidence audit",exact:true}).isVisible());
      assert.deepEqual(await audit.locator("li").allTextContents(),[
        "hill-untimed-report • no verified availability time",
        "island-later-report • available after cutoff",
        "island-reopening-plan • plan, not verified route state"
      ]);
      await noOverflow("assisted final and audit open");
      // Exercise native disclosure and ensure the visible evidence digest wraps on small screens.
      await reach("arm");
      await tab(); assert.equal(await active(),"reset"); // Next is disabled at the final phase.
      await tab(); assert.equal(await page.evaluate(()=>document.activeElement.tagName),"SUMMARY");
      await press("Enter");
      assert.equal(await timeline.locator("details").getAttribute("open"),"");
      assert.equal(await timeline.locator("code").innerText(),CASE_DIGEST);
      await noOverflow("included evidence expanded");
      const shot=path.join(out,`rq5-${width}.png`);
      await page.screenshot({path:shot,fullPage:true,animations:"disabled"});
      await reach("arm"); await press("ArrowDown");
      assert.equal(await arm.inputValue(),"unaided"); await phase("1 of 2");
      assert(await audit.isHidden() && await auditButton.isHidden());
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff"]);
      await tab(); assert.equal(await active(),"advance");
      await press("Enter"); await baseline("unaided");
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff","Selected dispatch (simulated only)"]);
      await noOverflow("unaided final");
      await reach("arm"); await press("ArrowDown");
      assert.equal(await arm.inputValue(),"automated"); await phase("1 of 3");
      await tab(); assert.equal(await active(),"advance"); await press("Enter"); await phase("2 of 3");
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff","Optimizer recommendation"]);
      await press("Enter"); await baseline("automated");
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff","Optimizer recommendation","Selected dispatch (simulated only)"]);
      await noOverflow("automated final");
      await reach("reset"); await press("Enter"); await phase("1 of 3");
      assert.deepEqual(await headlines(),["Fixed evidence and cutoff"]);
      assert(await auditButton.isHidden());
      assert.deepEqual(errors,[]); assert.deepEqual(http,[]); assert.deepEqual(blocked,[]); assert.deepEqual(leaks,[]);
      summaries.push({viewport_px:{width,height},native_keyboard:true,labels:true,no_input_controls:true,
                      no_participant_claims:true,baseline:resultPlan,no_horizontal_overflow_states:layout,
                      page_errors:errors,http_requests:http,routed_requests:blocked,websocket_requests:leaks,
                      captured_png_sha256:sha(fs.readFileSync(shot))});
      await context.close();
    }
  } finally { await browser.close(); }
  const report={source_commit:SRC,branch_head_at_assignment:BRANCH_AT_QA,source_git_blob:BLOB,index_sha256:HTML,
                chromium:browser.version(),chromium_executable_sha256:CHROME,node:process.version,
                playwright:lib("playwright/package.json").version,protocol:"offline file://, one local Linux Chromium engine",
                scope:"Scripted fictional replay, no real participants, deployment, screen reader, touch hardware, or operational claims",
                viewports:summaries};
  fs.writeFileSync(path.join(out,"browser-qa.json"),JSON.stringify(report,null,2)+"\n",{flag:"wx"});
  console.log("PASS actual offline Chromium "+report.chromium+" at "+summaries.map(s=>s.viewport_px.width).join(", ")+" CSS pixels");
}
main().catch(e=>{console.error(e.stack);process.exitCode=1;});
