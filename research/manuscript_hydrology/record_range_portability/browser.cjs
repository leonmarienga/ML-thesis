/* Usage: node browser.cjs '/absolute/path to extracted package' */
const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL,fileURLToPath}=require('node:url');
const {existsSync}=require('node:fs');
const {chromium}=require('playwright');
(async()=>{
  const root=path.resolve(process.argv[2]);
  const start=pathToFileURL(path.join(root,'START_HERE.html')).href;
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_BIN||'/usr/bin/chromium',headless:true});
  try {
    const context=await browser.newContext({offline:true});
    const page=await context.newPage();
    const errors=[], outbound=[];
    context.on('request',r=>{if(/^https?:/.test(r.url())) outbound.push(r.url());});
    page.on('pageerror',e=>errors.push(e.message));
    await page.goto(start,{waitUntil:'load'});
    const links=await page.locator('a[href]').evaluateAll(as=>as.map(a=>a.href));
    assert.equal(links.length,16);
    for (const link of links) {
      assert.equal(new URL(link).protocol,'file:');
      assert.ok(fileURLToPath(link).startsWith(root+path.sep));
      assert.ok(existsSync(fileURLToPath(link)));
    }
    const pages=links.filter(h=>h.endsWith('.html'));
    assert.equal(pages.length,8);
    const read=[];
    for (const target of pages) {
      await page.goto(target,{waitUntil:'load'});
      assert.equal(page.url(),target);
      assert.ok(await page.title());
      assert.ok((await page.locator('body').innerText()).trim().length>100);
      read.push(path.relative(root,fileURLToPath(target)));
    }
    assert.deepEqual([errors,outbound],[[],[]]);
    console.log(JSON.stringify({indexEntries:links.length,loadedHtml:read,pageErrors:0,httpRequests:0},null,2));
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
