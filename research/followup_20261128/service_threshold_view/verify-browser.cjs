"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const {pathToFileURL}=require("node:url");
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||"playwright-core");
const [pageFile,ledger]=process.argv.slice(2);
const rows=fs.readFileSync(ledger,"utf8").trim().split("\n").slice(1).map(r=>r.split(","));
const pct=n=>n+"%";
const range=ns=>Math.min(...ns)+"–"+Math.max(...ns)+"%";
const decimal=s=>{const [a,b=1]=s.split("/").map(Number);return (a/b).toFixed(2);};
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:["--no-sandbox"]});
 try{
  let count=0;
  for(const width of [1180,390,320]){
   const page=await browser.newPage({viewport:{width,height:800},offline:true});
   const external=[],errors=[];
   page.on("request",r=>{if(!r.url().startsWith("file:")) external.push(r.url());});
   page.on("pageerror",e=>errors.push(String(e)));
   await page.goto(pathToFileURL(path.resolve(pageFile)).href);
   const slider=page.getByLabel("Chance both routes succeed");
   await slider.focus();
   await slider.press("End");
   assert.equal(await slider.inputValue(),"70");
   await slider.press("Home");
   assert.equal(await slider.inputValue(),"50");
   const pairs=[[80,70],[95,95],[70,60],[95,55]], requests=[[1,1],[2,1],[2,2]];
   for(const [i,pq] of pairs.entries()){
    await page.locator("#pair").selectOption(String(i));
    for(const [k,t] of requests.entries()){
     await page.locator("#need").selectOption(String(k));
     const relevant=rows.filter(r=>pq.join(",")===r.slice(0,2).join(",")&&t.join(",")===r.slice(4,6).join(","));
     const js=[...new Set(relevant.map(r=>r[2]))];
     assert.equal(await slider.getAttribute("min"),js[0]);
     assert.equal(await slider.getAttribute("max"),js.at(-1));
     for(const j of js){
      await slider.evaluate((e,v)=>{e.value=v;e.dispatchEvent(new Event("input"));},j);
      const expected=relevant.filter(r=>r[2]===j).map(r=>[
       ...r.slice(6,9).map(pct),range(relevant.filter(s=>s[3]===r[3]).map(s=>+s[8]))
      ]);
      const display=await page.locator("[data-plan]").evaluateAll(els=>els.map(e=>[...e.querySelectorAll("dd")].map(d=>d.textContent)));
      assert.deepEqual(display,expected);
      const unmet=decimal(relevant[0][9]);
      assert.match(await page.locator("#volume").textContent(),new RegExp(unmet+" crates in every plan"));
      assert.deepEqual(await page.locator("#law").textContent(),
        "Neither: "+(100-pq[0]-pq[1]+Number(j))+"% · A only: "+(pq[0]-j)+"% · B only: "+(pq[1]-j)+"% · Both: "+j+"%");
      count+=display.length;
     }
    }
   }
   assert.ok(await page.locator("main").evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
   await page.close();
  }
  assert.equal(count,1728);
  console.log("Verified",count,"rendered plan rows at 1180, 390 and 320 pixels; keyboard, no overflow, no external requests, no errors.");
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
