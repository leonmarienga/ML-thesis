'use strict';
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright-core');
const expected=[0,9,17,20,24,28,30,37,39,42,48,58];
const JOPLIN=[9,17,30,39,42,48];
const times = (ids)=>ids.map(id=>Number(id.slice(10,12)));
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',args:['--no-sandbox']});
 try{
  const results=[];
  for(const width of [1180,390,320]){
   const p=await b.newPage({viewport:{width,height:850},offline:true});
   const requests=[],errors=[];
   await p.route(/^https?:/,r=>{requests.push(r.request().url());return r.abort();});
   p.on('pageerror',e=>errors.push(String(e)));
   await p.goto(pathToFileURL(process.argv[2]).href);
   const initial = await p.locator('#rows article').count();
   assert.equal(initial,7);
   assert.equal(await p.locator('#review-content').textContent(),'');
   await p.locator('#cutoff').focus();
   await p.keyboard.press('ArrowLeft');
   assert.equal(await p.locator('#clock').textContent(),'22:29');
   assert.equal(await p.locator('#rows article').count(),6);
   let states=0,exports=0;
   for(const mode of ['issued','review']){
    await p.locator(`input[value="${mode}"]`).check();
    for(let k=0;k<=60;k++){
     const out=await p.evaluate((value)=>{
      const input=document.querySelector('#cutoff');
      input.value=value;input.dispatchEvent(new Event('input',{bubbles:true}));
      return {ids:[...document.querySelectorAll('#rows article')].map(a=>a.dataset.id),
        named:document.querySelector('#count').textContent,
        review:document.querySelector('#review-content').textContent,
        hidden:document.querySelector('#review').hidden,
        overflow:document.documentElement.scrollWidth>innerWidth+1};
     },k);
     const ids=expected.slice(0,expected.findIndex(t=>t>k)<0?expected.length:expected.findIndex(t=>t>k));
     assert.deepEqual(times(out.ids),ids);
     assert.equal(out.named,`${ids.length} scoped issued products · ${JOPLIN.filter(t=>t<=k).length} mention Joplin`);
     assert.equal(out.hidden,mode==='issued');
     assert.equal(out.review.includes('0030 addressed a different storm circulation'),mode==='review');
     assert.equal(out.review.includes('Start of Jasper County record'),mode==='review');
     assert.equal(out.overflow,false);
     states++;
     if([8,17,30,38,39,60].includes(k)){
      assert.equal(await p.locator('#snapshot-text').inputValue(),'');
      await p.locator('#save').click();
      assert.ok(await p.locator('#snapshot-text').isVisible());
      const content=JSON.parse(await p.locator('#snapshot-text').inputValue());
      const t=k===60?'2300':`22${String(k).padStart(2,'0')}`;
      assert.equal(content.mode,mode);
      assert.equal(content.cutoff_utc,`${t.slice(0,2)}:${t.slice(2)}`);
      assert.equal(content.evidence_commit.length,40);
      assert.deepEqual(times(content.issued_products.map(x=>x.archive_id)),ids);
      assert.equal(Object.hasOwn(content,'retrospective'),mode==='review');
      if(mode==='review') {
        assert.deepEqual(content.retrospective.issue_to_nws_events_minutes,[17,19,21]);
        assert.equal(content.retrospective.events.length,6);
      }
      exports++;
     }
    }
   }
   await p.locator('input[value="issued"]').check();
   assert.equal(await p.locator('#review-content').textContent(),'');
   assert.ok(await p.locator('#review').isHidden());
   assert.ok(await p.locator('#snapshot').isHidden());
   assert.equal(await p.locator('#snapshot-text').inputValue(),'');
   await p.locator('#cutoff').focus(); await p.keyboard.press('Home');
   for(let i=0;i<30;i++) await p.keyboard.press('ArrowRight');
   assert.equal(await p.locator('#clock').textContent(),'22:30');
   const detail=p.locator('#rows article').nth(1).locator('summary');
   await detail.focus();await p.keyboard.press('Enter');
   assert.equal(await detail.locator('..').evaluate(e=>e.open),true);
   assert.match(await detail.locator('..').textContent(),/444b0404/);
   await p.evaluate(()=>window.scrollTo(0,0));
   if(process.env.SCREENSHOT_PREFIX)await p.screenshot({path:process.env.SCREENSHOT_PREFIX+width+'.png'});
   assert.deepEqual(requests,[]);assert.deepEqual(errors,[]);
   results.push({width,states,exports,keyboardCutoff:true,keyboardArchiveDetail:true,externalRequests:requests.length,errors:errors.length});
   await p.close();
  }
  console.log(JSON.stringify({chromium:b.version(),results},null,2));
 }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
