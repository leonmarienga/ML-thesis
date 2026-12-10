'use strict';
const fs=require('node:fs'), z=require('node:zlib'), assert=require('node:assert/strict');
const [sheet,summary]=process.argv.slice(2);
const named=JSON.parse(fs.readFileSync(summary,'utf8'));
const csv=(sheet.endsWith('.gz')?z.gunzipSync(fs.readFileSync(sheet)):fs.readFileSync(sheet)).toString().trim().split('\n').slice(1);
const margins=[2,6,2,6], laws=new Set(),plans=new Set(),rows=new Map();
const arrivals=[[0,0],[1,0],[0,1],[1,1]];
let nominalAllOne=[16,0], nominalMin=[32,0], lawSensitive=0;
for(const row of csv){
 const [p,l,...raw]=row.split(','); const x=[...p].map(Number),u=[...l].map(Number);
 const k=p+':'+l; assert(!rows.has(k));
 assert(x.length===6&&x.every(y=>y>=0&&y<=2)&&x.reduce((a,b)=>a+b,0)===6);
 assert(u.length===4&&u.every((y,i)=>y>=0&&y<=margins[i])&&u.reduce((a,b)=>a+b,0)===8);
 const v=[0,0,0,0,0];
 arrivals.forEach(([a,b],i)=>{
   for(const local of ['A','B']){
     const prob=local==='A'?u[i]:margins[i]-u[i], ks=[];
     for(let j=0;j<6;j+=2){
       const poolA=(local==='A')+2*b+(a-b)*x[j], poolB=(local==='B')+2*b+(a-b)*x[j+1];
       const formed=Array.from({length:2},(_,n)=>n+1).filter(k=>k<=poolA&&k<=poolB).length;
       ks.push(formed);
     }
     const min=Math.min(...ks);
     assert(min<=a+b,'statewise least-zone upper bound');
     const points=[min,ks[0]+ks[1]+ks[2],Number(ks.every(k=>k>0)),Number(ks.every(k=>k===2)),6*(a+b)];
     points.forEach((value,j)=>{v[j]+=prob*value;});
   }
 });
 assert.deepEqual(v,raw.map(Number)); assert(v[4]===120);
 plans.add(p); laws.add(l); rows.set(k,v);
 if(l==='1313'){nominalAllOne=[Math.min(nominalAllOne[0],v[2]),Math.max(nominalAllOne[1],v[2])];
                 nominalMin=[Math.min(nominalMin[0],v[0]),Math.max(nominalMin[1],v[0])];}
}
assert.equal(plans.size,141);assert.equal(laws.size,55);assert.equal(rows.size,141*55);
const bound=[20,60,14,6,120];
assert([...laws].every(l=>JSON.stringify(rows.get('111111:'+l))===JSON.stringify(bound)));
const greater=(a,b)=>a[0]>b[0]||(a[0]===b[0]&&a[1]>b[1]);
const worst=p=>[0,1].map(i=>Math.min(...[...laws].map(l=>rows.get(p+':'+l)[i])));
const robustBest=[...plans].filter(p=>![...plans].some(q=>greater(worst(q),worst(p))));
assert.deepEqual(robustBest,['111111']); assert.equal(named.robust_ties,1);
assert.deepEqual(worst('111111'),named.joint_robust_target);
const nomBest=[...plans].filter(p=>![...plans].some(q=>greater(rows.get(q+':1313'),rows.get(p+':1313'))));
assert.deepEqual(nomBest,['111111']);
for(const p of plans)if(new Set([...laws].map(l=>rows.get(p+':'+l)[1])).size>1)lawSensitive++;
console.log(JSON.stringify({verified_cells:rows.size,nominalAllOne_16:nominalAllOne,nominalMin_16:nominalMin,lawSensitivePlansOnTotalKits:lawSensitive},null,2));
