import assert from 'node:assert/strict';

// Entirely fictional integer clocks and obligations in millions.
const candidates = [
  {id:'A', end:10, event:'a', final:20, targetVerifiedAt:45},
  {id:'B', end:12, event:'b', final:80, targetVerifiedAt:60},
  {id:'C', end:15, event:'c', final:95, targetVerifiedAt:null},
  {id:'D', end:18, event:'d', final:35, targetVerifiedAt:90},
  {id:'E', end:21, event:'held', final:10, targetVerifiedAt:32},
  {id:'F', end:45, event:'f', final:70, targetVerifiedAt:75},
  {id:'G', end:null, event:'g', final:25, targetVerifiedAt:53},
  {id:'H', end:47, event:'h', final:55, targetVerifiedAt:60},
];
function fit(cutoff, rows, requireVerified) {
  const eligible = rows.filter(e => e.event !== 'held' && e.end !== null && e.end < cutoff &&
    (!requireVerified || (e.targetVerifiedAt !== null && e.targetVerifiedAt < cutoff)));
  const vals = eligible.map(e=>e.final).sort((a,b)=>a-b);
  const n=vals.length;
  const median = n ? (vals[(n-1)>>1]+vals[n>>1])/2 : null;
  return {ids:eligible.map(e=>e.id).join(''), median, alert:median===null?null:median>=50};
}
const output = [40,60,80,100].map(cutoff=>({
  cutoff, eventOnly:fit(cutoff,candidates,false), mature:fit(cutoff,candidates,true)
}));
assert.deepEqual(output.map(r=>r.eventOnly.ids), ['ABCD','ABCDFH','ABCDFH','ABCDFH']);
assert.deepEqual(output.map(r=>r.eventOnly.median), [57.5,62.5,62.5,62.5]);
assert.deepEqual(output.map(r=>r.mature.ids), ['','A','ABFH','ABDFH']);
assert.deepEqual(output.map(r=>r.mature.median), [null,20,62.5,55]);
const changed = candidates.map(e=>e.id==='C' ? {...e,final:0}: e);
assert.equal(fit(60,changed,false).alert,false);
assert.equal(fit(60,candidates,false).alert,true);
assert.deepEqual(fit(60,changed,true),fit(60,candidates,true));
console.log(JSON.stringify(output,null,2));
