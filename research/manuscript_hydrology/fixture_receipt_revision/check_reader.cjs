const assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url");
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||"playwright-core");
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:["--no-sandbox"]});
 let all=[];
 try {
  for (const width of [1180,390,320]) {
   const page=await browser.newPage({viewport:{width,height:800}});
   const requests=[],errors=[];
   await page.route(/^https?:/,r=>{requests.push(r.request().url());return r.abort();});
   page.on("pageerror",e=>errors.push(String(e)));
   await page.goto(pathToFileURL(process.argv[2]).href);
   const a=await page.evaluate(async()=>{
    await Promise.all([...document.images].map(x=>x.decode()));
    const links=[...document.querySelectorAll('a[href^="#"]')];
    return {figures:document.images.length,tables:document.querySelectorAll("table").length,
      math:document.querySelectorAll("math").length,links:links.length,
      valid:links.every(x=>!!document.getElementById(decodeURIComponent(x.hash.slice(1)))),
      overflow:document.documentElement.scrollWidth>innerWidth};
   });
   assert.deepEqual(a,{figures:11,tables:34,math:132,links:32,valid:true,overflow:false});
   const rain=page.locator("table").filter({hasText:"nominal 18 March"});
   assert.equal(await rain.count(),1);
   assert.match(await rain.innerText(),/44\.64/);
   assert.match(await rain.innerText(),/67\.74/);
   assert.equal(await page.getByRole("heading",{name:/4\.21 Reference sensitivity/}).count(),1);
   const link=page.getByRole("link",{name:"Appendix V Timing and causal stock safeguards",exact:true});
   await link.focus();await page.keyboard.press("Enter");
   assert.equal(new URL(page.url()).hash,"#appendix-v-timing-and-causal-stock-safeguards");
   assert.equal(await page.locator("#appendix-v-timing-and-causal-stock-safeguards").count(),1);
   assert.deepEqual([requests,errors],[[],[]]);
   all.push({width,...a,appendix_v_keyboard:true,requests:0,errors:0});
   await page.close();
  }
 } finally {await browser.close();}
 console.log(JSON.stringify(all,null,2));
})().catch(e=>{console.error(e);process.exitCode=1});
