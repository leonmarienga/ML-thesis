import assert from 'node:assert/strict';

const a1={id:'A',revision:1,requested:6,received:1};
const a2={id:'A',revision:2,requested:2,received:2};
const a3={id:'A',revision:3,requested:0,received:5}; // explicit cancellation
const duplicate={...a2,received:6};
const fixed=[{id:'B',revision:1,requested:5,received:0},
             {id:'C',revision:1,requested:4,received:0}];
const finals=[0,5,4];
function ingest(rows,cutoff,mode) {
  const book=new Map(), versions=new Map();
  for(const r of rows) {
    if(r.received>cutoff) continue;
    const key=r.id+'/'+r.revision;
    if(mode==='versioned' && versions.has(key) && versions.get(key)!==r.requested)
      throw Error('conflicting approved revision');
    versions.set(key,r.requested);
    if(mode==='arrival' || !book.has(r.id) || r.revision>book.get(r.id).revision) book.set(r.id,r);
  }
  let left=8;
  return ['A','B','C'].map(id=>{
    const x=Math.min(left,book.get(id)?.requested??0);
    left-=x;
    return x;
  });
}
function plans(xs) {
  return xs.length===0?[[]]:xs.flatMap((x,i)=>plans(xs.filter((_,j)=>j!==i)).map(z=>[x,...z]));
}
const states=plans([a1,a2,a3,duplicate]);
assert.equal(states.length,24);
const tally={}, effects={};
for(const rows of states) {
  const byVersion=ingest([...fixed,...rows],7,'versioned');
  assert.deepEqual(byVersion,[0,5,3]);
  const byArrival=ingest([...fixed,...rows],7,'arrival');
  const key=byArrival.join(',');
  tally[key]=(tally[key]??0)+1;
  effects[key]=byArrival.map((x,i)=>Math.min(x,finals[i])).reduce((a,b)=>a+b,0);
}
assert.deepEqual(tally,{'2,5,1':12,'0,5,3':6,'6,2,0':6});
assert.deepEqual(effects,{'2,5,1':6,'0,5,3':8,'6,2,0':2});
const byClock=[1,4,5,7].map(cut=>[cut,ingest([...fixed,a1,a2,a3,duplicate],cut,'versioned')]);
assert.deepEqual(byClock,[[1,[6,2,0]],[4,[2,5,1]],[5,[0,5,3]],[7,[0,5,3]]]);
assert.throws(()=>ingest([a2,{...a2,requested:4}],4,'versioned'),/conflicting/);
const average=Object.keys(tally).reduce((sum,k)=>sum+tally[k]*effects[k],0)/24;
assert.equal(average,5.5);
console.log(JSON.stringify({byClock,tally,effects,average,versionedUseful:8},null,2));
