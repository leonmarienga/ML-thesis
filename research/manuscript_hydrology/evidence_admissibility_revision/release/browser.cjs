const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright-core');
(async()=>{
  const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true});
  const rows=[];
  try{
    for(const width of [1180,390,320]){
      const p=await b.newPage({viewport:{width,height:800},offline:true});
      const requests=[],errors=[];
      p.on('request',r=>{if(/^https?:/i.test(r.url()))requests.push(r.url());});
      p.on('pageerror',e=>errors.push(String(e)));
      await p.goto(pathToFileURL(path.resolve(process.argv[2],'evidence-admissibility/reading-copy.html')).href);
      const table=p.getByRole('table').filter({hasText:'Fictional wildfire observation schedule'});
      await table.waitFor();
      assert.equal(await table.locator('tbody tr').count(),3);
      assert.equal(await table.getByRole('link').count(),3);
      assert.match(await table.innerText(),/1,178\.2[\s\S]+71 h 10 min[\s\S]+35\.83[\s\S]+63\.89[\s\S]+12 days/);
      const evidence=table.getByRole('link',{name:'exact audit'}).first();
      await evidence.focus();
      assert.equal(await p.locator(':focus').innerText(),'exact audit');
      const first = await p.locator(':focus').getAttribute('href');
      await p.keyboard.press('Tab');
      assert.notEqual(await p.locator(':focus').getAttribute('href'),first);
      assert.equal(await p.locator(':focus').innerText(),'exact audit');
      const stats=await p.evaluate(async()=>{
        await Promise.all([...document.images].map(x=>x.decode()));
        const els=[...document.querySelectorAll('table')];
        const t=els.find(e=>e.innerText.replace(/\s+/g,' ').includes('Fictional wildfire observation schedule'));
        const bounds=t.getBoundingClientRect();
        return {png:document.images.length,svg:document.querySelectorAll('svg').length,
          math:document.querySelectorAll('math').length,table_width:Math.round(bounds.width),
          table_in_viewport:bounds.left>=-1&&bounds.right<=window.innerWidth+1,
          viewport:window.innerWidth,total_page_width:document.documentElement.scrollWidth};
      });
      assert.deepEqual([stats.png,stats.svg,stats.math], [2,9,41]);
      assert.deepEqual([requests,errors],[[],[]]);
      rows.push({width,...stats,keyboard_focus:true,remote_requests:0,errors:0});
      await p.close();
    }
  } finally {await b.close();}
  console.log(JSON.stringify(rows,null,2));
})().catch(e=>{console.error(e);process.exitCode=1;});
