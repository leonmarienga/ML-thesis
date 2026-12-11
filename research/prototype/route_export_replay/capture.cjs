'use strict';
const assert=require('node:assert/strict'), fs=require('node:fs'), path=require('node:path');
const {createHash}=require('node:crypto'), {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const digest=b=>createHash('sha256').update(b).digest('hex');
const [html,out]=process.argv.slice(2);
(async()=>{
  const viewer=fs.readFileSync(html);
  assert.equal(digest(viewer),'1516cbebdd6040838bc417b407849196b97b6beb5656f4e54fe54dc753710d01');
  fs.mkdirSync(out);
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:['--no-sandbox']});
  try{
    for(const width of [1180,390]) for(let m=0;m<4;m++){
      const page=await browser.newPage({viewport:{width,height:870},acceptDownloads:true,offline:true});
      const errors=[],remote=[];
      page.on('request',r=>{if(/^https?:/.test(r.url()))remote.push(r.url());});
      page.on('pageerror',e=>errors.push(e.message));
      await page.goto(pathToFileURL(path.resolve(html)).href);
      {
        await page.locator('#margins').selectOption(String(m));
        for(const key of ['low','nom','high']){
          const preset=page.locator('[data-set="'+key+'"]');
          await preset.click();
          assert.equal(await preset.getAttribute('aria-pressed'),'true');
          const [download]=await Promise.all([page.waitForEvent('download'),page.locator('#export').click()]);
          assert.equal(download.suggestedFilename(),'fictional-route-comparison.json');
          const bytes=fs.readFileSync(await download.path());
          const snapshot=JSON.parse(bytes);
          const displayed=await page.locator('#cards .card').evaluateAll(cards=>cards.map(c=>[...c.querySelectorAll('.metric strong')].map(x=>Number(x.textContent.slice(0,-1)))));
          const ordered=['min','total','half','zero','worst','guarantee'];
          displayed.forEach((d,j)=>d.forEach((x,i)=>assert.ok(Math.abs(x-snapshot.policies[j].metricsPercent[ordered[i]])<=0.000501)));
          assert.equal(snapshot.both,Number(await page.locator('#joint').inputValue()));
          fs.writeFileSync(path.join(out,width+'-'+m+'-'+key+'.json'),bytes,{flag:'wx'});
        }
      }
      assert.deepEqual([errors,remote],[[],[]]);
      await page.close();
    }
    console.log('24 user-triggered Chromium downloads, two widths, no page errors or HTTP(S) requests.');
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
