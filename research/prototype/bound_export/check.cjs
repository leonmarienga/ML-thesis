const {chromium}=require(process.env.PLAYWRIGHT_CORE || 'playwright-core');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH || undefined,headless:true,args:['--no-sandbox']});
try{
 for(const width of [320,960]){
  const page=await browser.newPage({viewport:{width,height:760},offline:true});
  const net=[];page.on('request',r=>{if(r.url().startsWith('http'))net.push(r.url());});
  await page.goto(pathToFileURL(resolve('reviewer.html')).href);
  const labels=['historical_event_brief',null,'retrospective_archive','fictional_policy_comparison',null];
  for(let i=0;i<5;i++){
   const summary=page.locator('summary').nth(i);
   await summary.focus();await page.keyboard.press('Enter');
   const box=page.locator('#manifest-'+i);assert(await box.isVisible());
   const m=JSON.parse(await box.textContent());
   assert.equal(m.export_type??null,labels[i]);
   assert.equal(m.status,labels[i]?'admit':'withhold');
   assert.equal(m.fixture_only,true);assert.equal(m.operational_recommendation,false);
   assert.equal('records' in m,false);
   if(!labels[i])assert.equal('selected' in m,false);
   assert.match(m.registry_sha256,/^[0-9a-f]{64}$/);
  }
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.equal(net.length,0);await page.close();
 }
 console.log('10 keyboard-open manifest checks passed at 320px and 960px, offline');
}finally{await browser.close();}
})().catch(e=>{console.error(e); process.exitCode=1;});
