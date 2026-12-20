import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const d=JSON.parse(readFileSync('results.json'));
assert.equal(d.denominator,32);
assert.equal(d.plan_count,45);
assert.equal(d.rows.length,18);
let checked=0;
for(const r of d.rows){
  const samples=[];
  for(let n=0;n<8;n++){
    const air=[n&1,(n>>1)&1,(n>>2)&1];
    const frequency=4+((air.reduce((a,b)=>a+b)%2)?-1:1)*r.parity_t;
    for(let rep=0;rep<frequency;rep++)samples.push(air);
  }
  assert.equal(samples.length,32);
  assert.equal(samples.filter(s=>s.every(x=>x)).length,4-r.parity_t);
  for(let j=0;j<3;j++) {
    assert.equal(samples.filter(s=>s[j]).length,16);
    assert.equal(samples.filter(s=>s[j]&&s[(j+1)%3]).length,8);
  }
  for(const [a,b,c,total,minimum,floor] of r.all_plans) {
    assert.equal(a+b+c,8);
    let T=0,M=0,F=0;
    for(const [u,v,w] of samples){
      const local=[u?0:Math.min(4,a),v?0:Math.min(4,b)];
      const cap=w?0:Math.min(c,r.central_cap);
      const l=local[0]+local[1];
      T+=l+Math.min(8-l,cap);
      const required=h=>local.reduce((s,x)=>s+Math.max(0,h-x),0);
      M+=[1,2,3,4].filter(h=>required(h)<=cap).length;
      F+=Number(required(2)<=cap);
      checked++;
    }
    assert.deepEqual([T,M,F],[total,minimum,floor]);
  }
  for(let k=0;k<3;k++){
    const vmax=Math.max(...r.all_plans.map(x=>x[k+3]));
    assert.equal(vmax,r.best_numerators[k]);
    assert.deepEqual(r.best_plans[k],r.all_plans.filter(x=>x[k+3]===vmax).map(x=>x.slice(0,3)));
  }
}
console.log(checked+' Concrete world/placement values checked; 810 result rows, all optimal tie sets and identical one- and two-way outage margins.');
