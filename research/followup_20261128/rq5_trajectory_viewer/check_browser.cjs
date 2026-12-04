'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright-core');
(async()=>{
  const [html,path]=process.argv.slice(2);
  const fixture=JSON.parse(fs.readFileSync(path,'utf8'));
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
  const widths=[];
  try {
    for(const width of [1180,390,320]){
      const page=await browser.newPage({viewport:{width,height:880},offline:true});
      const requests=[],errors=[];
      page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});
      page.on('pageerror',e=>errors.push(String(e)));
      await page.goto(pathToFileURL(html).href);
      const scenario=page.getByLabel('Hybrid RED shipment'),packet=page.getByLabel('Packet to inspect');
      const cards=page.locator('.card'); let visited=0;
      assert.equal(await page.getByRole('heading',{name:'Tabletop decision replay'}).count(),1);
      await scenario.focus(); await scenario.press('End'); await scenario.press('Enter');
      assert.equal(await scenario.inputValue(),'empty');
      await packet.focus(); await packet.press('End'); await packet.press('Enter');
      assert.equal(await packet.inputValue(),'2');
      for(const [s,v] of Object.entries(fixture.scenarios)){
        await scenario.selectOption(s);
        for(const i of [0,1,2]){
          await packet.selectOption(String(i));
          const actual=JSON.parse(await page.getByLabel('Read-only JSON receipt').inputValue());
          assert.equal(actual.scenario,s);
          assert.deepEqual(actual.shared_packet,fixture.packets[i]);
          assert.equal(actual.upstream_commit,fixture.upstream_commit);
          assert.equal(await cards.count(),3);
          for(const [k,rows] of Object.entries(v.events)){
            const row=rows[i], card=page.locator(`[data-regime="${k}"]`);
            assert.deepEqual(actual.arms[k],row);
            assert.equal(await card.locator('dd').nth(0).textContent(),row.stock_before[0]+' → '+row.stock_after[0]);
            const pill=card.locator('.pill');
            assert.equal(await pill.getAttribute('data-state'),row.feasible===true?'accepted':row.feasible===false?'invalid':'missing');
            if(row.primary===null) assert.equal(await card.locator('dd').nth(2).textContent(),'Not scored');
            if(row.primary?.[0]===0)assert.equal(await card.locator('dd').nth(2).textContent(),'0% (0)');
          }
          assert.ok((await page.getByRole('status').textContent()).includes(fixture.packets[i].name));
          assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false);
          visited++;
        }
      }
      await scenario.selectOption('hold'); await packet.selectOption('1');
      const select=page.getByRole('button',{name:'Select receipt text'});
      await select.focus(); await select.press('Enter');
      assert.deepEqual(await page.evaluate(()=>{
        const el=document.querySelector('#receipt');return [document.activeElement===el,el.selectionStart,el.selectionEnd===el.value.length,el.readOnly];
      }),[true,0,true,true]);
      if(process.env.SCREENSHOT_DIR){
        await page.locator('header').scrollIntoViewIfNeeded();
        await page.screenshot({path:process.env.SCREENSHOT_DIR+'/tabletop-'+width+'.png',fullPage:true});
      }
      assert.deepEqual(requests,[]); assert.deepEqual(errors,[]);
      widths.push({width,visited,verifiedCards:visited*3,networkRequests:0,errors:0,keyboard:true,receiptSelection:true});
      await page.close();
    }
  } finally {await browser.close();}
  console.log(JSON.stringify({browser:browser.version(),widths},null,2));
})().catch(err=>{console.error(err);process.exitCode=1;});
