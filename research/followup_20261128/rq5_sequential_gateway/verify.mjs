import assert from 'node:assert/strict';
import fs from 'node:fs';
const read=f=>JSON.parse(fs.readFileSync(new URL(f,import.meta.url),'utf8'));
const cards=read('inputs/cards.json');
const base=read('inputs/PLANS.json');
const report=read('RESULTS.json');
const valid=(a,b,c,s)=>a+b<=s && a+b<=c.handling &&
 a<=c.route[0] && b<=c.route[1] &&
 a*c.upper[0]<=10000*c.need[0] && b*c.upper[1]<=10000*c.need[1];
const better=(a,b)=>a.findIndex((v,i)=>v!==b[i])>=0 &&
 a[a.findIndex((v,i)=>v!==b[i])]>b[a.findIndex((v,i)=>v!==b[i])];
const advice=(card,s)=>{
 // Scale the minimum coverage by both demands and 10,000 to avoid rounding.
 let rank=[-1], q;
 for(let a=0;a<=s;a++)for(let b=0;b<=s-a;b++)if(valid(a,b,card,s)){
   const d=a*card.point[0],e=b*card.point[1], r=[
      Math.min(d*card.need[1],e*card.need[0]), d+e,-a-b,-a,-b];
   if(better(r,rank)){rank=r;q=[a,b]}
 }
 return q;
};
let stockChecks=0,adviceChecks=0;
for(const [v,arms] of Object.entries(report.ledgers))for(const [arm,rows] of Object.entries(arms)){
 let stock=8;
 rows.forEach((r,i)=>{
  const card=cards[i], wants=r.requested;
  assert.equal(r.packet,card.name);
  assert.equal(r.before,stock);
  if(arm==='hybrid'){assert.deepEqual(r.review_advice,advice(card,stock));adviceChecks++}
  else assert.equal(r.review_advice,null);
  if(arm==='ai_only'){assert.deepEqual(wants,advice(card,stock));adviceChecks++}
  if(arm==='human_only') assert.deepEqual(wants,[[2,2],[2,0],[1,1]][i]);
  const status=!wants?'missing':valid(...wants,card,stock)?'dispatched':'infeasible';
  assert.equal(r.status,status);
  if(status==='dispatched')stock-=wants[0]+wants[1];
  assert.equal(r.after,stock);
  stockChecks++;
 });
 assert.deepEqual(rows,base[v][arm]);
}
assert.equal(stockChecks,27);
assert.equal(adviceChecks,18);
assert.equal(report.terminal_rows,stockChecks);
assert.equal(Object.values(report.public_responses).reduce((x,y)=>x+y,0),144);
console.log('27 stock and disposition checks; 18 independent direct policy checks; all archive plan rows matched.');
