const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright-core');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:['--no-sandbox']});
 const out=[];
 try {
  for (const width of [1180,390,320]) {
   const page=await browser.newPage({viewport:{width,height:800},offline:true});
   const requests=[], errors=[];
   page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
   page.on('pageerror',e=>errors.push(String(e)));
   await page.goto(pathToFileURL(process.argv[2]).href);
   await page.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));
   assert.match(await page.title(),/Decision assurance revision/);
   const counts=await page.evaluate(()=>({
      images:document.images.length,tables:document.querySelectorAll('table').length,
      math:document.querySelectorAll('math').length,pageFits:document.documentElement.scrollWidth<=innerWidth,
   }));
   assert.deepEqual(counts,{images:11,tables:36,math:132,pageFits:true});
   for (const expected of [/3\.23 Versioned evidence/,/4\.23 Additional tests/,/5\.16 Fewer assumptions/])
      await page.getByRole('heading',{name:expected}).waitFor();
   const table=page.getByRole('table',{name:/T25.*Follow-up evidence checks/i});
   await table.focus();
   assert.equal(await table.evaluate(e=>document.activeElement===e),true);
   assert.equal(await table.locator('tbody tr').count(),8);
   const scrollable=await table.evaluate(e=>e.scrollWidth>e.clientWidth);
   assert.equal(scrollable,width<=390);
   if(scrollable){
    await page.keyboard.press('ArrowRight');
    await page.waitForFunction(()=>document.querySelector('#t25-comparison').scrollLeft>0);
   }
   const link=page.getByRole('link',{name:'Appendix V Timing and causal stock safeguards',exact:true});
   await link.focus();
   await page.keyboard.press('Enter');
   assert.equal(new URL(page.url()).hash,'#appendix-v-timing-and-causal-stock-safeguards');
   assert.deepEqual(requests,[]);assert.deepEqual(errors,[]);
   out.push({width,...counts,table_keyboard_scroll:scrollable,appendix_keyboard:true,remote_requests:0,page_errors:0});
   await page.close();
  }
  console.log(JSON.stringify({chromium:browser.version(),checks:out},null,2));
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
