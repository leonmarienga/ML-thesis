'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {gunzipSync}=require('node:zlib');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright-core');
const [html,inputs]=process.argv.slice(2);
const packets=['RED','BLUE','GREEN'], policies=['point','interval'];
const paths={contrast:['cards.json','RECEIPT.json.gz'],null:['cards-null.json','NULL-RECEIPT.json.gz']};
const data={};
for(const [group,[card,zip]] of Object.entries(paths)){
  const cards=JSON.parse(fs.readFileSync(path.join(inputs,card),'utf8'));
  const traces=JSON.parse(gunzipSync(fs.readFileSync(path.join(inputs,zip)))).receipts;
  data[group]={cards,traces};
}
function pair([a,b]){return a+' west, '+b+' east';}
function exact([n,d]){return d===1?String(n):n+'/'+d;}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:['--no-sandbox']});
  const widths=[];
  try{
    for(const width of [1180,390,320]){
      const page=await browser.newPage({viewport:{width,height:880},offline:true});
      const errors=[],resources=[];
      page.on('request',r=>{if(!r.url().startsWith('file:'))resources.push(r.url());});
      page.on('pageerror',e=>errors.push(String(e)));
      await page.goto(pathToFileURL(html).href);
      const group=page.getByLabel('Card set'),packet=page.getByLabel('Packet',{exact:true}),
            tier=page.getByLabel('Evaluator-only arrivals'),receipt=page.getByLabel('Read-only JSON receipt');
      let states=0;
      await tier.focus(); await tier.press('End'); await tier.press('Enter');
      assert.equal(await tier.inputValue(),'stress');
      await packet.selectOption('BLUE');assert.equal(await tier.inputValue(),'point');
      assert.equal(await tier.locator('[value=stress]').count(),0);
      for(const [g,{cards,traces}] of Object.entries(data)){
        await group.selectOption(g);
        for(const [i,p] of packets.entries()){
          await packet.selectOption(p);
          for(const t of ['lower','point','upper',...(p==='RED'?['stress']:[])]){
            await tier.selectOption(t);
            const r=JSON.parse(await receipt.inputValue());
            assert.equal(r.checkpoint,'1283610c7ed0be16c99cacfe21870dc9da510501');
            assert.deepEqual([r.cardSet,r.packet,r.tier,r.planning],[g,p,t,cards[i]]);
            assert.equal(await page.locator('.card').count(),2);
            for(const a of policies){
              const z=traces.find(x=>x.policy===a&&x.path[i]===t).ledger[i];
              const c=page.locator('[data-policy='+a+']');
              assert.ok(Number.isSafeInteger(z.stock_before) && Number.isSafeInteger(z.stock_after));
              assert.deepEqual(r.dispatch[a],{sent:z.sent,before:z.stock_before,after:z.stock_after});
              assert.deepEqual(r.scoring.realized,z.realized_arrival_bp);
              assert.deepEqual(r.scoring.policies[a],{primary:z.primary,delivery:z.weighted_delivered});
              assert.deepEqual(await c.locator('dd').allTextContents(),[
                z.stock_before+' → '+z.stock_after,pair(z.sent),
                (100*z.primary[0]/z.primary[1]).toLocaleString('en-US',{maximumFractionDigits:3})
                +'% ('+exact(z.primary)+')',exact(z.weighted_delivered)]);
              assert.equal(await page.locator('#realized').textContent(),'Observed: '+
                z.realized_arrival_bp.map(n=>n/100+'%').join(' west, ')+' east');
            }
            assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false);
            states++;
          }
        }
      }
      await group.selectOption('contrast');await packet.selectOption('RED'); await tier.selectOption('lower');
      const btn=page.getByRole('button',{name:'Select receipt text'});
      await btn.focus();await btn.press('Enter');
      assert.equal(await receipt.evaluate(e=>e.readOnly&&document.activeElement===e&&
             e.selectionStart===0&&e.selectionEnd===e.value.length),true);
      assert.deepEqual([errors,resources],[[],[]]);
      if(process.env.SCREENSHOT_DIR){
        await page.locator('header').scrollIntoViewIfNeeded();
        await tier.focus(); await receipt.evaluate(e=>{e.selectionStart=0;e.selectionEnd=0;e.scrollTop=0;});
        await page.screenshot({path:path.join(process.env.SCREENSHOT_DIR,width+'.png'),fullPage:true});
      }
      widths.push({width,states,cards:states*2,networkRequests:resources.length,errors:errors.length,
                   keyboard:true,receiptSelection:true,stressFallback:true});
      await page.close();
    }
    process.stdout.write(JSON.stringify({browser:browser.version(),widths},null,2)+'\n');
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
