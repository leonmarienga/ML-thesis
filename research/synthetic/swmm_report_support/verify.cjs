"use strict";
const assert=require("node:assert/strict"), fs=require("node:fs"), path=require("node:path");
const crypto=require("node:crypto");
const [folder,parent,ledger]=process.argv.slice(2);
const original=JSON.parse(fs.readFileSync(parent)), got=JSON.parse(fs.readFileSync(ledger));
const stats=new Map();
function gcd(a,b){return b?gcd(b,a%b):a;}
const fraction=(n,d)=>{const k=gcd(n,d); return d===k ? String(n/k) : (n/k)+"/"+(d/k);};
assert.equal(new Set(original.rows.map(r=>r.id)).size,48);
assert.equal(Object.keys(got.cases).length,48);
assert.equal(Object.keys(got.series_sha256).length,48);
assert.equal(got.scale,10000);
for (const row of original.rows){
 const raw=fs.readFileSync(path.join(folder,row.id+".rpt"),"utf8");
 const s1=raw.split("<<< Subcatchment S1 >>>")[1].split("<<<")[0];
 const vector=new Map();
 for(const m of s1.matchAll(/^ +01\/03\/2000 +(\d\d):(\d\d):00 +[-.\d]+ +[-.\d]+ +(\d+)\.(\d{4})[ \t]*$/gm)){
  const k=60*Number(m[1])+Number(m[2]);
  assert.ok(!vector.has(k)); vector.set(k,10000*Number(m[3])+Number(m[4]));
 }
 assert.ok([240,241].includes(vector.size));
 const q=Array.from({length:240},(_,k)=>vector.get(k));
 assert.ok(q.every(Number.isInteger));
 const ref=q.reduce((a,x)=>x>a?x:a,0);
 assert.equal(Math.round(10000*row.peak_lps),ref);
 assert.equal(got.series_sha256[row.id],crypto.createHash("sha256").update(q.join(",")).digest("hex"));
 const c=got.cases[row.id];
 assert.equal(c.grid,row.grid);assert.equal(c.probe,row.probe);assert.equal(c.reference,ref);
 for(const d of [5,15,30]){
  const peaks=new Array(d).fill(0), totals=new Array(240/d).fill(0);
  for(let m=0;m<240;m++){
   const p=m%d;
   if(q[m]>peaks[p])peaks[p]=q[m];
   totals[Math.trunc(m/d)]+=q[m];
  }
  const largest=Math.max(...totals);
  assert.deepEqual(c.cadence[d],{point_peaks:peaks,peak_block_sum:largest});
  if(!row.probe)continue;
  const key=row.grid+":"+d;
  const log=stats.get(key)??{losses:[], missed:0, blockMissed:0, blockLoss:0, highCases:0};
  log.losses.push(...peaks.map(p=>ref-p));
  log.missed+=peaks.filter(p=>p<500000 && ref>=500000).length;
  if(largest<500000*d && ref>=500000)log.blockMissed++;
  if(ref>=500000)log.highCases++;
  log.blockLoss=Math.max(log.blockLoss,ref*d-largest);
  stats.set(key,log);
 }
}
for(const s of got.summary){
 const g=stats.get(s.grid+":"+s.cadence);
 assert.equal(s.point_cases,g.losses.length);
 assert.equal(s.max_point_loss,Math.max(...g.losses));
 assert.equal(s.worst_case_count,g.losses.filter(x=>x===s.max_point_loss).length);
 assert.equal(s.max_block_loss_lps,fraction(g.blockLoss,s.cadence*10000));
 assert.equal(s.point_below_50,g.missed);assert.equal(s.block_below_50,g.blockMissed);
 const [a,b]=[1,7].map(days=>got.cases["horton_day"+days+"_six_hours_probe_"+s.grid].cadence[s.cadence].point_peaks);
 const changes=b.map((v,i)=>v-a[i]);
 assert.equal(s.contrast_min,Math.min(...changes));assert.equal(s.contrast_max,Math.max(...changes));
 assert.equal(s.contrast_zero,changes.filter(x=>x===0).length);
 assert.equal(s.contrast_negative,changes.filter(x=>x<0).length);
 console.log(s.grid,s.cadence,"minutes:",g.highCases,"of 12 one-minute reference peaks reach 50 L/s;");
}
assert.equal(got.summary.length,6);
console.log("48 vectors, 2400 phase peaks, 144 block peaks and six summaries match.");
