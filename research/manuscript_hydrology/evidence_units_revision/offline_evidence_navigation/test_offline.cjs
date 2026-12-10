"use strict";
const A=require('node:assert/strict'),{chromium}=require(process.env.PLAYWRIGHT_REQUIRE||'playwright-core');
const fs=require('node:fs'),p=require('node:path'),{pathToFileURL,fileURLToPath}=require('node:url');
(async()=>{
 const root=p.resolve(process.argv[2]), old=p.join(root,'evidence-units','reading-copy.html');
 const fixed=p.join(root,'evidence-units','reading-copy-with-local-evidence.html');
 const expected=new Map(fs.readFileSync(process.argv[3],'utf8').trim().split('\n').slice(2).map(row=>row.split('\t')));
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_BIN,headless:true});
 try {
  for(const width of [1180,390]){
   const c=await browser.newContext({offline:true,viewport:{width,height:850}});const page=await c.newPage();
   const errors=[],remote=[];c.on('request',r=>{if(/^https?:/.test(r.url()))remote.push(r.url())});
   page.on('pageerror',e=>errors.push(String(e)));
   const snapshot=()=>page.evaluate(()=>({
     content:document.body.innerText, anchors:[...document.querySelectorAll('a[href]')].map(x=>x.getAttribute('href')),
     internal:[...document.querySelectorAll('a[href^="#"]')].every(x=>document.getElementById(decodeURIComponent(x.hash.slice(1)))),
     images:[...document.images].every(i=>i.complete&&i.naturalWidth),
   }));
   await page.goto(pathToFileURL(old).href);
   const before=await snapshot();
   await page.goto(pathToFileURL(fixed).href);
   const after=await snapshot();
   A.equal(before.content,after.content);A.ok(after.images&&after.internal);
   A.deepEqual(after.anchors,before.anchors.map(x=>expected.get(x)||x));
   const targets=[...new Set(after.anchors.filter(x=>x.startsWith('../evidence/')))];
   A.equal(targets.length,22);
   for(const dest of targets){
     const url=new URL(dest,pathToFileURL(fixed)); const file=fileURLToPath(url);
     A.ok(file.startsWith(root+p.sep));A.ok(fs.statSync(file).isFile());
     const link=page.locator('a[href="'+dest+'"]').first();
     A.equal(await link.getAttribute('href'),dest);
     const request=await c.newPage();
     try{await request.goto(url.href);const b=await request.locator('body').innerText();
         A.ok(b.trim().length>=100);A.equal(request.url(),url.href);}
     finally{await request.close();}
   }
   A.deepEqual([errors,remote],[[],[]]);
   console.log(JSON.stringify({width,resolvedLocalFiles:targets.length,totalAnchors:after.anchors.length,internal:after.anchors.filter(x=>x.startsWith('#')).length,remoteRequests:remote.length,pageErrors:errors.length}));
   await c.close();
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
