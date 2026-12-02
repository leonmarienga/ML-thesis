const {chromium}=require("playwright");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const p=require("node:path");
const {pathToFileURL}=require("node:url");
const crypto=require("node:crypto");
const [input,csv,binary]=process.argv.slice(2);
const asf=s=>s.split("/").map(Number).reduce((x,y)=>x/y);
const rows=fs.readFileSync(csv,"utf8").trim().split("\n").slice(1).map(x=>x.split(","));
const expect=[[.6,.6],[.72,.72],[.8,.8],[.8,.6]];
const check=(a,b)=>assert.ok(Math.abs(a-b)<1e-9,[a,b].join(" != "));
(async()=>{
const browser=await chromium.launch({executablePath:binary? p.resolve(binary):undefined,
  args:["--no-sandbox","--disable-background-networking"]});
try {
const context=await browser.newContext({offline:true,acceptDownloads:true,viewport:{width:1180,height:950}});
const errors=[],outbound=[];
async function open(){
 const page=await context.newPage();
 page.on("pageerror",e=>errors.push(e.message));
 page.on("request",r=>{if(/^https?:/.test(r.url()))outbound.push(r.url())});
 await page.goto(pathToFileURL(p.resolve(input)).href);
 return page;
}
let page=await open();
assert.match(await page.locator("#reading").innerText(),/0\.736 percentage points lower/);
await page.getByRole("textbox",{name:"Opening chance for each route"}).count().then(x=>assert.equal(x,0));
assert.equal(await page.getByRole("combobox",{name:"Opening chance for each route"}).count(),1);
assert.equal(await page.getByRole("slider",{name:/Chance both routes open/}).count(),1);
let count=0;
for(let j=0;j<4;j++){
 if(j>0){await page.close();page=await open();}
 await page.locator("#margins").selectOption(String(j));
 for(const [btn,law] of [["Lowest","lower"],["Independence","independent"],["Highest","upper"]]){
  const b=page.getByRole("button",{name:btn,exact:true});await b.click();
  assert.equal(await b.getAttribute("aria-pressed"),"true");
  const [download]=await Promise.all([page.waitForEvent("download",{timeout:7000}),page.locator("#export").click()]);
  assert.equal(download.suggestedFilename(),"fictional-route-comparison.json");
  const data=JSON.parse(fs.readFileSync(await download.path(),"utf8"));
  assert.equal(data.fictional,true);
  check(data.scenarioWeights.reduce((a,b)=>a+b,0),data.denominator);
  assert.ok(data.scenarioWeights.every(x=>x>=0));
  check(data.scenarioWeights[1]+data.scenarioWeights[3],data.routeA);
  check(data.scenarioWeights[2]+data.scenarioWeights[3],data.routeB);
  for(let i=0;i<2;i++){
   const row=rows.find(x=>asf(x[0])===expect[j][0]&&asf(x[1])===expect[j][1]&&x[2]===["independent","ambiguity_aware"][i]&&x[3]===law);
   assert.ok(row);
   check(data.both/data.denominator,asf(row[4]));
   assert.deepEqual(data.policies[i].plan,row.slice(5,9).map(Number));
   for(const [k,c] of [["min",9],["total",10],["half",11],["zero",12],["guarantee",13]]){
    check(data.policies[i].metricsPercent[k],100*asf(row[c]));
   }
   const w=page.locator("#cards article").nth(i).locator(".metric strong").first();
   check(Number((await w.innerText()).replace("%","")),100*asf(row[9]));
   count++;
  }
  await download.delete();
 }
}
await page.locator("#margins").selectOption("1");
const slider=page.getByRole("slider",{name:/Chance both routes open/});
await slider.focus();await page.keyboard.press("Home");
assert.equal(await slider.getAttribute("aria-valuetext"),"44%");
assert.match(await page.locator("#reading").innerText(),/2\.4 percentage points higher/);
await page.keyboard.press("End");
assert.equal(await slider.getAttribute("aria-valuetext"),"72%");
assert.match(await page.locator("#reading").innerText(),/8\.8 percentage points lower/);
await page.keyboard.press("ArrowLeft");
assert.equal(await slider.getAttribute("aria-valuetext"),"71.84%");
const widths=[1180,390,320];
for(const width of widths){
 await page.setViewportSize({width,height:900});
 await page.locator("summary").click();
 const full=await page.evaluate(()=>document.documentElement.scrollWidth);
 assert.ok(full<=width,[full,width].join(" > "));
 await page.locator("summary").click();
}
assert.deepEqual(outbound,[]);assert.deepEqual(errors,[]);
const sha256=crypto.createHash("sha256").update(fs.readFileSync(input)).digest("hex");
console.log(JSON.stringify({browser:browser.version(),sha256,archived_rows_checked:count,viewport_widths:widths,
  keyboard_cases:3,offline_exports:12,outbound_requests:outbound.length,page_errors:errors.length},null,2));
} finally {await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
