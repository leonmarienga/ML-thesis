const assert=require("node:assert/strict");
const path=require("node:path");
const {pathToFileURL}=require("node:url");
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||"playwright-core");
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH,args:["--no-sandbox"]});
 const results=[];
 try{
  for(const width of [320,390,1180]){
   const p=await browser.newPage({viewport:{width,height:800}});
   const errors=[],traffic=[];
   p.on("pageerror",e=>errors.push(String(e)));
   await p.route(/^https?:/,req=>{traffic.push(req.request().url());return req.abort()});
   await p.goto(pathToFileURL(path.resolve(process.argv[2]||"viewer.html")).href);
   const m=p.locator("#comparison article");
   assert.equal(await m.count(),5);
   assert.equal(await p.locator("#comparison .diff").count(),2);
   assert.match(await p.locator("#comparison [data-key=overlay-jul11]").innerText(),/20\.58 ft printed · 20\.65 ft approved/);
   assert.match(await p.locator("#comparison [data-key=notice-jul11]").innerText(),/archive at printed precision 21\.1 ft/);
   assert.equal(await p.locator("#cutoff").isVisible(),false);
   if(process.env.PROOF_DIR)await p.screenshot({path:path.join(process.env.PROOF_DIR,`archive-${width}.png`),fullPage:true});
   await p.getByLabel("Archive comparison",{exact:true}).focus();
   await p.keyboard.press("ArrowRight");
   assert.equal(await p.getByLabel("Available by cutoff",{exact:true}).isChecked(),true);
   assert.equal(await p.locator("#review").isVisible(),false);
   await p.locator("#reasons summary").focus();
   await p.keyboard.press("Enter");
   assert.equal(await p.locator("#blocked").isVisible(),true);
   for(const [key,accepted,overlay] of [
     ["ju10","source-jul10","later than the cutoff"],["ju11","source-jul11","later than the cutoff"],
     ["graph","source-jul11","Different observation version"]
   ]){
    await p.locator("#profile").selectOption(key);
    assert.equal(await p.locator("#decision").innerText(),"No feature admitted. No decision recommendation.");
    const blocks=p.locator("#blocked article");
    assert.equal(await blocks.count(),9);
    assert.match(await p.locator(`#blocked [data-key=${accepted}]`).innerText(),/No exact receipt/);
    assert.ok((await p.locator("#blocked [data-key=overlay-jul11]").innerText()).includes(overlay));
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
   }
   if(process.env.PROOF_DIR)await p.screenshot({path:path.join(process.env.PROOF_DIR,`cutoff-${width}.png`),fullPage:true});
   await p.getByLabel("Available by cutoff",{exact:true}).focus();
   await p.keyboard.press("ArrowLeft");
   assert.equal(await p.locator("#review").isVisible(),true);
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
   assert.deepEqual([errors,traffic],[[],[]]);
   results.push({width,cutoffs:3,actualAdmissions:0,archivalRows:5,mismatches:2,keyboard:true,requests:0,errors:0,noOverflow:true});
   await p.close();
  }
 }finally{await browser.close();}
 console.log(JSON.stringify(results,null,2));
})().catch(e=>{console.error(e);process.exitCode=1});
