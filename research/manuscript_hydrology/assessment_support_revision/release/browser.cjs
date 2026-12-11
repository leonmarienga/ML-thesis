"use strict";
const A=require("node:assert/strict"), fs=require("node:fs"), p=require("node:path");
const {pathToFileURL,fileURLToPath}=require("node:url");
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||"playwright");
const entries={"viewer-i40.html":"Disaster relief decision support",
  "viewer-joint-reserve.html":"Reserve Placement Lab",
  "viewer-joplin-evidence.html":"Which warning was for this storm?",
  "viewer-route-dependence.html":"When both relief routes need to open",
  "viewer-service-thresholds.html":"Minimum delivery is not full delivery",
  "prototype-rq5.html":"Fictional dispatch trace"};
(async()=>{
 const root=p.resolve(process.argv[2]);
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:["--no-sandbox"]});
 try{
  for(const width of [1180,390]){
   const context=await browser.newContext({offline:true,viewport:{width,height:850}});
   const page=await context.newPage(), errors=[], remote=[];
   page.on("pageerror",e=>errors.push(String(e)));
   context.on("request",r=>{if(/^https?:/.test(r.url()))remote.push(r.url())});
   const file=p.join(root,"assessment-support","reading-copy.html");
   const reader=pathToFileURL(file);
   await page.goto(reader.href);
   const v=await page.evaluate(()=>({
      internal:[...document.querySelectorAll('a[href^="#"]')].every(x=>document.getElementById(decodeURIComponent(x.hash.slice(1)))),
      local:[...document.querySelectorAll('a[href^="../evidence/"]')].map(x=>x.href),
      figures:document.querySelectorAll("svg,img").length,
      images:[...document.images].every(i=>i.complete&&i.naturalWidth),
      tableRows:[...document.querySelectorAll("table")].find(t=>t.caption?.textContent.startsWith("T31."))?.rows.length,
   }));
   A.equal(v.figures,11); A.ok(v.internal&&v.images); A.equal(v.tableRows,6);
   A.equal(v.local.length,23); A.equal(new Set(v.local).size,22);
   for (const url of new Set(v.local)) {
     const target=fs.realpathSync(fileURLToPath(url));
     A.ok(target.startsWith(root+p.sep)&&fs.statSync(target).isFile());
   }
   for(const url of [v.local[0],v.local.at(-1)]){
     await page.goto(url);
     A.ok((await page.locator("body").innerText()).trim().length>100);
   }
   for(const [entry,heading] of Object.entries(entries)){
     await page.goto(pathToFileURL(p.join(root,entry)).href);
     A.equal((await page.locator("h1").first().textContent()).trim(),heading);
   }
   A.deepEqual([errors,remote],[[],[]]);
   console.log(JSON.stringify({width,figures:v.figures,t31Rows:v.tableRows,archiveTargets:22,
      localAnchors:23,inheritedDemos:Object.keys(entries).length,remoteRequests:remote.length,pageErrors:errors.length}));
   await context.close();
  }
 } finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
