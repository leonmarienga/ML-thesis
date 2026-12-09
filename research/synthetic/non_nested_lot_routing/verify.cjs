const fs=require('node:fs'),zlib=require('node:zlib'),assert=require('node:assert/strict');
const rows=zlib.gunzipSync(fs.readFileSync('cells.jsonl.gz')).toString('utf8').trim().split('\n').map(JSON.parse);
const pol=['near','scarcity','mean','min','slack'];
const delta=[[0,0,0],[2,0,1],[0,1,2],[2,2,3],[1,3,0]];
let n=0,checked=0,nearFails=0,scarcityFails=0,tradeoff=0,stressSlackWins=0,stressSlackLosses=0;
const stats={};
for(const r of rows){
 const t=delta.map(d=>r.route.map((a,i)=>a+d[i]+r.margin));
 const group=r.masks.every(x=>x===7)?'complete_compatibility':'nonnested';
 stats[group]??={cells:0, nearFails:0, scarcityFails:0, rows:Object.fromEntries(pol.map(k=>[k,{ev4:0,worst:0,stress:0,ship:0}]))};
 stats[group].cells++;
 const apply=p=>{
   const xs=p.map((i,j)=>i===4?null:[r.life[i],j]);
   const totals=t.map(s=>xs.filter(x=>x&&x[0]>=s[x[1]]).length);
   const sl=t.slice(0,3).flatMap(s=>xs.filter(Boolean).map(([e,j])=>e-s[j]));
   return [p,totals,[totals.slice(0,3).reduce((a,x,i)=>a+x*r.law[i],0),
                   Math.min(...totals.slice(0,3)), Math.min(...(sl.length?sl:[-99])),
                   xs.filter(Boolean).length]];
 };
 const avail=(i,j)=>i===4 || ((r.masks[i] & (1<<j))!==0 && r.life[i]>=t[0][j]);
 const feasible=[];
 // List raw lot -> zone mappings; invert to a zone vector.
 for(let q=0;q<256;q++){
   const p=[4,4,4];let legal=true;
   for(let k=0;k<4;k++){
     const j=(q>>(2*k))&3;
     if(j<3) {if(p[j]!==4||!avail(k,j)){legal=false;break;} p[j]=k;}
   }
   if(legal) feasible.push(apply(p));
 }
 assert.equal(feasible.length,r.n); n+=r.n;
 const cmp=(a,b,idx)=>{
    for(const i of idx){if(a[2][i]!==b[2][i])return b[2][i]-a[2][i];}
    if(a[2][3]!==b[2][3])return a[2][3]-b[2][3];
    return a[0].join('').localeCompare(b[0].join(''));
 };
 const greedy=zones=>{
   const chosen=[4,4,4], remaining=[0,1,2,3];
   for(const j of zones){
     const x=remaining.filter(i=>avail(i,j)).sort((a,b)=>r.life[a]-r.life[b]||a-b)[0];
     if(x!==undefined){chosen[j]=x; remaining.splice(remaining.indexOf(x),1);}
   }
   return apply(chosen);
 };
 const eligibleCount=j=>[0,1,2,3].filter(i=>avail(i,j)).length;
 assert.deepEqual(r.choices.near,greedy([0,1,2]));
 assert.deepEqual(r.choices.scarcity,greedy([0,1,2].sort((a,b)=>eligibleCount(a)-eligibleCount(b)||a-b)));
 const axes={mean:[0],min:[1,0],slack:[0,2]};
 for(const k of pol){
   const x=r.choices[k];assert.ok(feasible.some(a=>a[0].join()===x[0].join()));assert.deepEqual(apply(x[0]),x);
   if(k in axes)assert.deepEqual([...feasible].sort((a,b)=>cmp(a,b,axes[k]))[0],x);
   const s=stats[group].rows[k];s.ev4+=x[2][0];s.worst+=x[2][1];s.stress+=x[1][3]+x[1][4];s.ship+=x[2][3];checked++;
 }
 const {near,scarcity,mean,min,slack}=r.choices;
 assert.equal(mean[2][0],slack[2][0]);
 nearFails+=Number(near[2][0]<mean[2][0]);scarcityFails+=Number(scarcity[2][0]<mean[2][0]);
 stats[group].nearFails+=Number(near[2][0]<mean[2][0]);
 stats[group].scarcityFails+=Number(scarcity[2][0]<mean[2][0]);
 tradeoff+=Number(mean[2][0]>min[2][0]&&mean[2][1]<min[2][1]);
 const test=x=>x[1][3]+x[1][4];stressSlackWins+=Number(test(slack)>test(mean));stressSlackLosses+=Number(test(slack)<test(mean));
}
assert.equal(rows.length,96);assert.equal(checked,480);
console.log(JSON.stringify({cells:rows.length,n,checked,nearFails,scarcityFails,tradeoff,stressSlackWins,stressSlackLosses,stats},null,2));
