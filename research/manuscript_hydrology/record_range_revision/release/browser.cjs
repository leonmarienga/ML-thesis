const assert = require("node:assert/strict");
const path = require("node:path");
const {pathToFileURL,fileURLToPath} = require("node:url");
const fs = require("node:fs");
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || "playwright-core");
(async()=>{
 const root=path.resolve(process.argv[2]);
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true});
 const observed=[];
 try {
  for (const width of [1180,390]) {
   const page=await browser.newPage({viewport:{width,height:800},offline:true});
   const errors=[],remote=[];
   page.on("request",req=>{if(/^https?:/.test(req.url()))remote.push(req.url())});
   page.on("pageerror",e=>errors.push(String(e)));
   await page.goto(pathToFileURL(path.join(root,"START_HERE.html")).href);
   await page.getByRole("heading",{name:"Record Identity and Measurement Range",exact:true}).waitFor();
   for(const url of await page.locator("a").evaluateAll(a=>a.map(x=>x.href)))
    assert(fs.existsSync(fileURLToPath(url)),url);
   await page.getByRole("link",{name:"Offline reading copy",exact:true}).click();
   assert(page.url().endsWith("/record-range/reading-copy.html"));
   assert.equal(await page.locator("h2[id^='chapter-']").count(),6);
   assert.equal(await page.locator("svg[alt], img[alt]").count(),11);
   await page.evaluate(()=>Promise.all([...document.images].map(img=>img.decode())));
   const caps=await page.locator("caption").allTextContents();
   assert(caps.some(c=>c.startsWith("T32."))&&caps.some(c=>c.startsWith("T33.")));
   const data=await page.locator("a[href]").evaluateAll(e=>e.map(a=>[a.getAttribute("href"),a.href,a.hash,!!document.getElementById(decodeURIComponent(a.hash.slice(1))) ]));
   for (const [hint,url,fragment,inDoc] of data) {
    if (hint.startsWith("#")) assert(inDoc,hint);
    else if (url.startsWith("file:")) assert(fs.existsSync(fileURLToPath(url)),url);
   }
   assert.deepEqual([errors,remote],[[],[]]);
   assert.equal(await page.locator("a[href^='source/']").count(),10);
   observed.push({width,chapters:6,figures:11,t32_t33:true,local_links_ok:true,errors:0,remote:0});
   await page.close();
  }
 } finally {await browser.close()}
 console.log(JSON.stringify(observed,null,2));
})().catch(e=>{console.error(e);process.exitCode=1});
