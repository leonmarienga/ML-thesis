'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright-core');
const [html,input]=process.argv.slice(2);
const rows=file=>fs.readFileSync(path.join(input,file),'ascii').trimEnd().split('\n').slice(1).map(s=>s.split(','));
function num(s){const [a,b]=s.split('/').map(Number);return a/(b||1);}
const policies=rows('policies.csv'),selection=rows('selection.csv');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true,args:['--no-sandbox']});
 try{
 let states=0,rendered=0;
 for(const width of [1180,390,320]){
  const page=await browser.newPage({viewport:{width,height:870},offline:true});
  const errors=[],resources=[];
  page.on('request',r=>{if(!r.url().startsWith('file:'))resources.push(r.url());});
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(html).href);
  const law=page.getByLabel('Probability both zones surge'),objective=page.getByLabel('Placement objective');
  await law.focus();await law.press('End');
  assert.equal(await law.inputValue(),'20');
  await law.press('Home');assert.equal(await law.inputValue(),'0');
  await page.locator('summary').focus();await page.locator('summary').press('Enter');
  assert.ok(await page.locator('details').evaluate(e=>e.open));
  for(const r of ['expected','minimax_loss','minimax_regret']){
   await objective.selectOption(r);
   for(let j=0;j<=20;j++){
    await law.selectOption(String(j));
    const jvalue=j/40;
    const relevant=policies.filter(x=>num(x[0])===jvalue);
    const chosen=selection.filter(x=>x[0]===r&&(r!=='expected'||num(x[1])===jvalue));
    const pset=new Set(chosen.map(x=>x.slice(2,5).join(' / ')));
    const actual=await page.locator('[data-plan]').evaluateAll(es=>es.map(e=>[
        ...Array.from(e.children,c=>c.textContent),e.dataset.optimal]));
    const expected=relevant.map(x=>{const p=x.slice(1,4).join(' / ');return [p,...x.slice(8),String(pset.has(p))];});
    assert.deepEqual(actual,expected);
    assert.ok((await page.locator('#summary').textContent()).includes('· '+chosen[0][5]+' units'));
    assert.ok((await page.locator('#names').textContent()).endsWith([...pset].join(' · ')));
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false);
    states++;rendered+=actual.length;
   }
  }
  assert.deepEqual([errors,resources],[[],[]]);
  assert.equal(await page.locator('input,textarea,form,a,iframe').count(),0);
  await objective.selectOption('expected');await law.selectOption('10');
  assert.match(await page.locator('#curve-text').textContent(),/all depot 7\/4.*split 2 \/ 2: 2/);
  await page.locator('summary').click();
  if(process.env.SCREENSHOT_DIR)await page.screenshot({path:path.join(process.env.SCREENSHOT_DIR,width+'.png'),fullPage:true});
  await page.close();
 }
 console.log('Chromium '+browser.version()+': '+states+' offline states; '+rendered+' placements matched at 1180, 390 and 320 px.');
 console.log('Keyboard, independence default landmark, no overflow, zero external requests and zero page errors.');
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
