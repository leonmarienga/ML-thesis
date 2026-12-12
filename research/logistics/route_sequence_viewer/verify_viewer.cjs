"use strict";
const {chromium}=require(process.env.PLAYWRIGHT_MODULE || "playwright");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {pathToFileURL}=require("node:url");
const [pagePath,sourcePath]=process.argv.slice(2);
const {choice}=JSON.parse(fs.readFileSync(sourcePath,"utf8"));
const statusText={returned:"Returned by tick 20",late_return:"Returned after shift",interrupted:"Route interrupted",unused:"Truck unused"};
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM, args:["--no-sandbox","--disable-dev-shm-usage"]});
 try{
 for(const width of [1180,390]){
  const page=await browser.newPage({viewport:{width,height:900},offline:true});
  const requests=[],errors=[];
  page.on("request",req=>requests.push(req.url()));
  page.on("pageerror",err=>errors.push(String(err)));
  const url=pathToFileURL(path.resolve(pagePath)).href;
  await page.goto(url);
  assert.equal(await page.locator("select#left").inputValue(),"direct/nominal");
  assert.equal(await page.locator("select#right").inputValue(),"flex/nominal");
  assert.match(await page.locator(".controls").innerText(),/Synthetic simulation only/);
  let panels=0;
  for(const side of ["left","right"]){
   const panel=page.locator("#plan-"+side);
   for(const plan of Object.keys(choice)){
    await page.selectOption("#"+side,plan);
    for(const group of ["design","held"]){
     for(const [key,expected] of Object.entries(choice[plan][group])){
      await page.selectOption("#scenario",key);
      assert.equal(await panel.getAttribute("data-choice"),plan);
      assert.equal(await panel.getAttribute("data-scenario"),key);
      assert.match(await page.locator("#context").innerText(),group==="held"?/^Held stress/:/^Design condition/);
      assert.deepEqual(await panel.locator(".metric strong").allTextContents(),[String(expected.total)+"/8",expected.min4*25+"%",String(expected.driving_ticks)]);
      const zones=await panel.locator(".zones li").allTextContents();
      for(let i=0;i<3;i++){
       assert.match(zones[i],new RegExp(expected.delivered[i]+" / "+[2,4,4][i]+" crates"));
       assert.ok(zones[i].includes("Deadline "+[9,14,16][i]));
      }
      assert.deepEqual(await panel.locator(".status").allTextContents(),expected.truck_status.map(x=>statusText[x]));
      for(let i=0;i<2;i++){
       const rows=panel.locator(".truck").nth(i).locator("[data-leg]");
       assert.deepEqual(await rows.evaluateAll(rr=>rr.map(r=>JSON.parse(r.dataset.leg))),expected.legs[i]);
       const texts=await rows.allTextContents();
       for(const [j,[from,to,start,finish,count]] of expected.legs[i].entries()){
        const prefix="DABC"[from]+" → "+"DABC"[to]+": depart "+start+" · "+(finish===null?"no finish":"finish "+finish);
        assert.ok(texts[j].startsWith(prefix));
        assert.ok(texts[j].endsWith(count+" useful "+(count===1?"crate":"crates")));
       }
      }
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
      panels++;
     }
    }
   }
  }
  await page.selectOption("#left","direct/nominal");
  await page.selectOption("#right","flex/nominal");
  const left=page.locator("#plan-left"),right=page.locator("#plan-right");
  await page.selectOption("#scenario","AB_closed");
  assert.match(await right.innerText(),/A → B: depart 4 · no finish · Blocked departure; no unloading/);
  assert.match(await right.innerText(),/Zone B\n0 \/ 4 crates/);
  await page.selectOption("#scenario","DB_delay");
  assert.match(await left.innerText(),/D → B: depart 8 · finish 19 · Unloaded after deadline/);
  assert.match(await left.innerText(),/Returned after shift/);
  await page.selectOption("#scenario","BD_closed");
  assert.match(await left.innerText(),/B → D: depart 14 · no finish · Blocked departure; depot not reached/);
  assert.match(await left.innerText(),/Zone B\n3 \/ 4 crates/);
  assert.deepEqual(requests.filter(x=>x!==url),[]);
  assert.deepEqual(errors,[]);
  if(process.env.SCREENSHOTS)await page.screenshot({path:path.join(process.env.SCREENSHOTS,width+".png"),fullPage:true});
  await page.close();
  console.log(width+"px: "+panels+" panels; no overflow, page errors or external requests; three explicit boundary examples passed.");
 }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
