const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const {spawnSync}=require('node:child_process');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright-core');
const gateway=path.resolve(process.env.GATEWAY_PATH||'../rq5_sequential_gateway');
const chrom=process.env.CHROMIUM_PATH;
const origin='http://sequential-fixture.test';
const html=fs.readFileSync(path.join(__dirname,'viewer.html'),'utf8');
const cards=['RED','BLUE','GREEN'];
const plans=[[2,1],[2,0],[1,1]];
const cardSpecs=JSON.parse(fs.readFileSync(path.join(gateway,'inputs/cards.json'),'utf8'));
function expectedAdvice(i,stock){
 const c=cardSpecs[i];
 const ranks=[];
 for(let a=0;a<=stock;a++)for(let b=0;b<=stock-a;b++){
  if(a+b>c.handling||a>c.route[0]||b>c.route[1]||
     a*c.upper[0]>c.need[0]*10000||b*c.upper[1]>c.need[1]*10000)continue;
  const x=a*c.point[0],y=b*c.point[1];
  ranks.push({q:[a,b],rank:[Math.min(x*c.need[1],y*c.need[0]),x+y,-a-b,-a,-b]});
 }
 ranks.sort((a,b)=>{for(let k=0;k<a.rank.length;k++)if(a.rank[k]!==b.rank[k])return b.rank[k]-a.rank[k];return 0});
 return ranks[0].q;
}
const phaseKeys={state:['packet','phase','stock'],initial:['status'],review:['status'],final:['packet','status']};
function keys(body){return Object.keys(body).sort()}
(async()=>{
 const work=fs.mkdtempSync(path.join(os.tmpdir(),'rq5-browser-'));
 let browser;
 try{
  browser=await chromium.launch({executablePath:chrom,headless:true,args:['--disable-dev-shm-usage']});
  const receipt={chromium:browser.version(),viewports:[]};
  for(const [width,height] of [[1180,850],[360,740]]){
   const db=path.join(work,width+'.sqlite');const row={width,height,contexts:[],wsgiResponses:0,reloads:0};receipt.viewports.push(row);
   async function create(name){
    const ctx=await browser.newContext({viewport:{width,height},serviceWorkers:'block'});
    const failures=[];const responses=[];
    await ctx.route('**/*',async route=>{
     try{
      const req=route.request();
      if(req.url()===origin+'/'&&req.method()==='GET') return await route.fulfill({contentType:'text/html',body:html});
      assert.equal(req.url(),origin+'/fixture');assert.equal(req.method(),'POST');
      assert.equal(req.headers()['content-type'],'application/json');
      const raw=req.postData();const q=JSON.parse(raw);
      const r=spawnSync('python3',['-I','-B',path.join(__dirname,'bridge.py'),gateway,db,name],{input:raw,encoding:'utf8'});
      assert.equal(r.status,0,r.stderr);const parsed=JSON.parse(r.stdout);
      assert.equal(parsed.headers['Cache-Control'],'private, no-store');
      assert.deepEqual(keys(parsed.body),parsed.status!==200?['error']:q.op==='review'&&name==='advised'?['advice','status']:phaseKeys[q.op]);
      responses.push({q,...parsed});row.wsgiResponses++;
      await route.fulfill({status:parsed.status,headers:{'Content-Type':'application/json','Cache-Control':'private, no-store'},body:JSON.stringify(parsed.body)});
     }catch(e){failures.push(String(e));await route.abort()}
    });
    const page=await ctx.newPage();
    page.on('pageerror',e=>failures.push(String(e)));
    await page.goto(origin+'/');
    return {ctx,page,failures,responses,name};
   }
   const pair=[await create('unaided'),await create('advised')];
   const heading=async(p,expected)=>{await p.waitForFunction(t=>document.querySelector('#packet').textContent===t,expected)};
   const stock=async(p,n)=>{await p.waitForFunction(s=>document.querySelector('#stock').textContent===String(s),n)};
   const raw=async(p,o)=>p.evaluate(async args=>{
     const r=await fetch('/fixture',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(args)});
     return {status:r.status,body:await r.json()};
   },o);
   const fill=async(p,values,label)=>{
    await p.getByLabel('Units for zone A').fill(String(values[0]));
    await p.getByLabel('Units for zone B').fill(String(values[1]));
    await p.getByRole('button',{name:label}).click();
   };
   const noAdvice=async(p)=>{
    assert.equal(await p.locator('#advice').isVisible(),false);
    assert.equal(await p.locator('#advice').textContent(),'');
   };
   for(const f of pair){
    const {page:p,name}=f;
    let left=8;const proof={exercise:name,packets:[],repeatedFinals:0,refusedChanges:0,refusedFuture:0};row.contexts.push(proof);
    for(let i=0;i<3;i++){
     const packet=cards[i],q=plans[i],after=left-q[0]-q[1];
     const next=cards[i+1]?'Packet '+cards[i+1]:'Exercise complete';
     await heading(p,'Packet '+packet);await stock(p,left);await noAdvice(p);
     assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
     if(i===0){
      assert.equal((await raw(p,{op:'final',packet:'GREEN',q})).status,409);proof.refusedFuture++;
      assert.deepEqual((await raw(p,{op:'state'})).body,{packet,stock:left,phase:'initial'});
     }
     await fill(p,[1,0],'Save draft');
     await p.getByRole('button',{name:'Open second look'}).waitFor();
     await p.reload();row.reloads++;await noAdvice(p);
     await p.getByRole('button',{name:'Open second look'}).click();
     await p.getByRole('button',{name:'Confirm final plan'}).waitFor();
     const reply=f.responses.filter(x=>x.q.op==='review').at(-1).body;
     if(name==='advised'){
      assert.deepEqual(reply.advice,expectedAdvice(i,left));
      assert.equal(await p.locator('#advice').textContent(),`Suggested allocation: zone A ${reply.advice[0]}, zone B ${reply.advice[1]}.`);
     }else await noAdvice(p);
     await p.reload();row.reloads++;await noAdvice(p);
     await p.getByRole('button',{name:'Open second look'}).click();
     await p.getByRole('button',{name:'Confirm final plan'}).waitFor();
     assert.deepEqual(f.responses.filter(x=>x.q.op==='review').at(-1).body,reply);
     await fill(p,q,'Confirm final plan');
     await heading(p,next);await stock(p,after);await noAdvice(p);
     assert.equal(await p.locator('#notice').textContent(),packet+': plan dispatched.');
     await p.reload();row.reloads++;await heading(p,next);await stock(p,after);
     assert.deepEqual(await raw(p,{op:'final',packet,q}),{status:200,body:{packet,status:'dispatched'}});proof.repeatedFinals++;
     assert.equal((await raw(p,{op:'final',packet,q:[0,0]})).status,409);proof.refusedChanges++;
     assert.deepEqual((await raw(p,{op:'state'})).body,{packet:cards[i+1]??null,stock:after,phase:i<2?'initial':'done'});
     proof.packets.push({packet,before:left,after,adviceVisible:name==='advised'});
     left=after;
    }
    assert.deepEqual(f.failures,[]);
   }
   for(const f of pair)await f.ctx.close();
  }
  console.log(JSON.stringify(receipt,null,2));
 }finally{if(browser)await browser.close();fs.rmSync(work,{recursive:true,force:true})}
})().catch(e=>{console.error(e);process.exitCode=1});
