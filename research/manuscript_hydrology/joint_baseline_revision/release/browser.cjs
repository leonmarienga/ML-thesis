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
      await p.goto(pathToFileURL(path.resolve(process.argv[2],'joint-baseline/reading-copy.html')).href);
      const table=p.getByRole('table').filter({hasText:'Advice carryover rehearsal'});
      await table.waitFor();
      assert.equal(await table.locator('tbody tr').count(),4);
      assert.equal(await table.getByRole('link').count(),4);
      assert.match(await table.innerText(),/72,091[\s\S]+0\.93258[\s\S]+304 to 322[\s\S]+\+2\.28/);
      const evidence=table.getByRole('link',{name:'Caldor infrared geometry'});
      await evidence.focus();
      assert.equal(await p.locator(':focus').innerText(),'Caldor infrared geometry');
      await p.keyboard.press('Tab');
      assert.equal(await p.locator(':focus').innerText(),'Three-zone lot assignments');
      const stats=await p.evaluate(async()=>{
        await Promise.all([...document.images].map(x=>x.decode()));
        const els=[...document.querySelectorAll('table')];
        const t=els.find(e=>e.innerText.replace(/\s+/g,' ').includes('Advice carryover rehearsal'));
        const bounds=t.getBoundingClientRect();
        return {png:document.images.length,svg:document.querySelectorAll('svg').length,
          math:document.querySelectorAll('math').length,table_width:Math.round(bounds.width),
          table_in_viewport:bounds.left>=-1&&bounds.right<=window.innerWidth+1,
          viewport:window.innerWidth,total_page_width:document.documentElement.scrollWidth};
      });
      assert.deepEqual([stats.png,stats.svg,stats.math], [2,9,35]);
      assert.deepEqual([requests,errors],[[],[]]);
      rows.push({width,...stats,keyboard_focus:true,remote_requests:0,errors:0});
      await p.close();
    }
  } finally {await b.close();}
  console.log(JSON.stringify(rows,null,2));
})().catch(e=>{console.error(e);process.exitCode=1;});
