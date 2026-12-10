const { chromium } = require(process.env.PLAYWRIGHT_REQUIRE || 'playwright-core');
const { pathToFileURL } = require('node:url');
const { resolve } = require('node:path');
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_BIN||'/usr/bin/chromium',args:['--no-sandbox']});
 const url=pathToFileURL(resolve(process.argv[2])).href;
 try{
  for(const width of [1180,390]){
   const p=await browser.newPage({viewport:{width,height:800},offline:true});
   const req=[], err=[];
   p.on('request',r=>{if(/^https?:/.test(r.url())) req.push(r.url())});
   p.on('pageerror',e=>err.push(String(e)));
   await p.goto(url);
   const s=await p.evaluate(()=>{
    const t=[...document.querySelectorAll('table')].find(t=>t.caption?.textContent.trim().startsWith('T29.'));
    if(!t)return null;
    const imgs=[...document.images];
    return {tableRows:t.querySelectorAll('tbody tr').length,tableRight:Math.round(t.getBoundingClientRect().right),
            figures:imgs.length+document.querySelectorAll("svg").length,broken:imgs.filter(x=>!x.complete||!x.naturalWidth).length,
            allEncoded:imgs.every(x=>x.src.startsWith('data:')),scrollWidth:document.documentElement.scrollWidth};
   });
   if(!s||s.tableRows!==6||s.figures!==11||s.broken||!s.allEncoded||err.length||req.length||s.tableRight>width+1)
     throw Error(JSON.stringify({width,s,err,req}));
   console.log(JSON.stringify({width,...s,remoteRequests:req.length,pageErrors:err.length}));
   await p.close();
  }
 } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1});
