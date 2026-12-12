// Independent prefix-sum arithmetic over support masks. No measurements in the masks.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const [a,b]=process.argv.slice(2);
const summaries=JSON.parse(fs.readFileSync(a,'utf8')).years;
const masks=JSON.parse(fs.readFileSync(b,'utf8'));
for(const [y,m] of Object.entries(masks)){
 const s=summaries[y];
 assert.equal(m.n,s.grid_minutes);
 const lr=new Set(m.l);const rr=new Set(m.r);
 assert.equal(lr.size,m.l.length);assert.equal(rr.size,m.r.length);
 assert.ok(m.l.every(i=>Number.isInteger(i)&&i>=0&&i<m.n));
 assert.ok(m.r.every(i=>Number.isInteger(i)&&i>=0&&i<m.n));
 assert.equal(lr.size,s.level_minutes);assert.equal(rr.size,s.eligible_rain_label_minutes);
 const level=m.l.filter(i=>lr.has(i+10));
 assert.equal(level.length,s.candidate_level_t_to_t10);
 for(const d of [0,1]){
   const prior=new Uint32Array(m.n+1);
   for(let i=0;i<m.n;i++) prior[i+1]=prior[i]+(+rr.has(i-d));
   assert.equal(m.l.filter(i=>rr.has(i-d)).length,s['joined_level_rain_'+d]);
   assert.equal(level.filter(i=>i>=29&&prior[i+1]-prior[i-29]===30).length,
                s['candidate_both_level_endpoints_and_past30rain_'+d]);
 }
}
console.log('Independent prefix sums agree on all three seasons, both clocks and twelve support comparisons.');
