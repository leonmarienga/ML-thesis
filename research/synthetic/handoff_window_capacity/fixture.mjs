import assert from 'node:assert/strict';

// All packets, demand, handler rates and times are fictional.
const DEMAND=6, STOCK=8, BOAT=3;
const plans=[2,3,4,5,6]; // sends to B; remaining sends to A, at most 6 each
function score(b,handling,windows){
  let pending=b, deliveredB=0;
  for(let j=0;j<windows;j++){
    const loaded=Math.min(pending,handling,BOAT);
    pending-=loaded;
    deliveredB+=loaded;
  }
  const a=STOCK-b;
  return {a,b:deliveredB,total:a+deliveredB,min:Math.min(a,deliveredB),stranded:pending};
}
const ranked=(plans,rank)=>plans.map(b=>[b,...rank(b)]).sort((a,b)=>
  b[1]-a[1]||b[2]-a[2]||a[0]-b[0])[0][0];
const metrics=[], cells=[];
for(const h of [1,2,3,4]){
  const nominal=ranked(plans,b=>{const a=score(b,h,2);return [a.min,a.total];});
  const robust=ranked(plans,b=>{
    const on=score(b,h,2),late=score(b,h,1);
    return [Math.min(on.min,late.min),Math.min(on.total,late.total)];
  });
  for(const b of plans) for(const w of [1,2]){
    const row=score(b,h,w), cap=w*Math.min(h,BOAT), delivered=Math.min(b,cap);
    assert.equal(row.b,delivered);
    assert.equal(row.stranded,b-delivered);
    assert.equal(row.a+row.b+row.stranded,STOCK);
    cells.push({h,sentB:b,w,...row});
  }
  metrics.push({h,nominal,robust,lateNominal:score(nominal,h,1),lateRobust:score(robust,h,1)});
}
assert.deepEqual(metrics.map(r=>[r.h,r.nominal,r.robust,r.lateNominal.total,r.lateRobust.total]),
[[1,2,2,7,7],[2,4,2,6,8],[3,4,3,7,8],[4,4,3,7,8]]);
console.log(JSON.stringify({metrics,cells},null,2));
