'use strict';
const assert=require('node:assert/strict'), fs=require('node:fs'), path=require('node:path');
const {createHash}=require('node:crypto'), {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const [html,out,archive]=process.argv.slice(2);
const historical=new Map(fs.readFileSync(archive,'utf8').trim().split('\n').map(l=>{
  const [m,p,d]=l.split(','); return [m+'-'+p,d];
}));
const digest=x=>createHash('sha256').update(x).digest('hex');
const margins=[[375,375],[450,450],[500,500],[500,375]], metrics=['min','total','half','zero','worst','guarantee'];
(async()=>{
  fs.mkdirSync(out);
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:['--no-sandbox']});
  let count=0, exhaustive=0, legacy=0;
  const byKey=new Map();
  try{
    for(const width of [1180,390]) for(let i=0;i<margins.length;i++){
      const page=await browser.newPage({viewport:{width,height:870},acceptDownloads:true,offline:true});
      const errors=[], remote=[];
      page.on('request',r=>{if(/^https?:/.test(r.url()))remote.push(r.url());});
      page.on('pageerror',e=>errors.push(e.message));
      await page.goto(pathToFileURL(path.resolve(html)).href);
      assert.equal(await page.locator('#export').getAttribute('aria-describedby'),'export-help');
      assert.ok(await page.locator('#export-help').isVisible());
      await page.locator('#margins').selectOption(String(i));
      const [a,b]=margins[i],low=Math.max(0,a+b-625),high=Math.min(a,b),ind=a*b/625;
      const set=[['low',low],['nom',ind],['high',high],['interiorA',low+1],['interiorB',high-1]];
      for(const [tag,expected] of set){
        if(tag.startsWith('interior')){
          await page.locator('[data-set="'+(tag.endsWith('A')?'low':'high')+'"]').click();
          await page.locator('#joint').press(tag.endsWith('A')?'ArrowRight':'ArrowLeft');
          assert.equal(await page.locator('button[aria-pressed=true]').count(),0);
        }else{
          const preset=page.locator('[data-set="'+tag+'"]');
          await preset.click();
          assert.equal(await preset.getAttribute('aria-pressed'),'true');
        }
        const [d]=await Promise.all([page.waitForEvent('download'),page.locator('#export').click()]);
        assert.equal(d.suggestedFilename(),'fictional-route-comparison-v1.json');
        const raw=fs.readFileSync(await d.path(),'utf8'), snapshot=JSON.parse(raw);
        assert.equal(snapshot.both,expected);
        assert.equal(Number(await page.locator('#joint').inputValue()),expected);
        const visible=await page.locator('#cards .card').evaluateAll(cards=>cards.map(c=>[...c.querySelectorAll('.metric strong')].map(x=>Number(x.textContent.slice(0,-1)))));
        visible.forEach((d,j)=>d.forEach((v,k)=>assert.ok(Math.abs(v-snapshot.policies[j].metricsPercent[metrics[k]])<=0.000501)));
        const key=i+'-'+tag;
        if(width===1180)byKey.set(key,digest(raw)); else assert.equal(digest(raw),byKey.get(key));
        if(!tag.startsWith('interior')){
          const {schema,baseViewerSha256,model,scenarioOpen,...legacyFields}=snapshot;
          assert.equal(digest(JSON.stringify(legacyFields,null,2)+'\n'),historical.get(key));
          legacy++;
        }
        fs.writeFileSync(path.join(out,width+'-'+key+'.json'),raw,{flag:'wx'});
        count++;
      }
      const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth);
      assert.equal(overflow,false);
      const full=await page.evaluate(async()=>{
        const slider=document.querySelector('#joint'),a=document.querySelector('#export'), rows=[];
        for(let n=Number(slider.min);n<=Number(slider.max);n++){
          slider.value=n;
          slider.dispatchEvent(new Event('input',{bubbles:true}));
          const response=await fetch(a.href);
          if(!response.ok) throw Error('Unusable export blob');
          const json=await response.json();
          if(json.both!==n) throw Error('Stale slider payload');
          rows.push(json);
        }
        return rows;
      });
      assert.equal(full.length,high-low+1);
      exhaustive+=full.length;
      fs.writeFileSync(path.join(out,width+'-'+i+'-grid.jsonl'),full.map(r=>JSON.stringify(r)).join('\n')+'\n',{flag:'wx'});
      assert.deepEqual([errors,remote],[[],[]]);
      await page.close();
    }
    console.log(count+' physical downloads; '+legacy+' exact legacy projections; '+exhaustive+' encoded grid payloads.');
    console.log('No HTTP(S) requests, page errors or viewport overflow.');
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
