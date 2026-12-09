const fs = require('node:fs'), assert = require('node:assert/strict');
const rows = require('node:zlib').gunzipSync(fs.readFileSync('worlds.jsonl.gz')).toString('utf8').trim().split('\n').map(JSON.parse);
const summary = {};
let locations=0, scans=0;
for (const r of rows) {
  const sum=[0,0]; let oracle=0, cc=0, n=0;
  for (const e of r.episodes) {
    // Every knot and endpoint is integral. The scan goes five units past the
    // final knot for unbounded labels, where the loss difference is constant.
    const stop=e.upper ?? Math.max(e.L,e.R,e.lower)+5;
    let lo=Infinity, hi=-Infinity;
    for (let y=e.lower; y<=stop; ++y) {
      const z=Math.abs(y-e.L)-Math.abs(y-e.R);
      lo=Math.min(lo,z); hi=Math.max(hi,z); scans++;
    }
    assert.deepEqual([lo, hi],e.bound);
    sum[0]+=lo; sum[1]+=hi; locations++;
    const actual=Math.abs(e.latent-e.L)-Math.abs(e.latent-e.R);
    assert.ok(lo<=actual && actual<=hi);
    oracle+=actual;
    if (e.upper!==null) {cc+=actual; n++;}
  }
  assert.deepEqual(sum,r.bound_sum);
  assert.equal(oracle,r.oracle_sum); assert.equal(cc,r.complete_case_sum);
  assert.equal(n,r.n_exact);
  const side=(x,y)=>x>0?'responsive':y<0?'low':'unresolved';
  assert.equal(side(...sum),r.robust_sign);
  assert.equal(side(oracle,oracle),r.oracle_sign);
  assert.equal(side(cc,cc),r.complete_case_sign);
  const key=r.mechanism+'/'+r.reading;
  const s=summary[key]??={worlds:0,certified:0,wrong_certification:0,
    opposite_complete_case:0,complete_case_ties:0,oracle_ties:0,span_sum:0};
  s.worlds++;
  if(r.robust_sign!=='unresolved') {
    s.certified++; if(r.robust_sign!==r.oracle_sign) s.wrong_certification++;
  }
  if(r.complete_case_sign==='unresolved') s.complete_case_ties++;
  if(r.oracle_sign==='unresolved') s.oracle_ties++;
  if(r.complete_case_sign!=='unresolved' && r.oracle_sign!=='unresolved' &&
      r.complete_case_sign!==r.oracle_sign) s.opposite_complete_case++;
  s.span_sum+=(sum[1]-sum[0]);
  if (r.n_exact < 12) {
    // Each marginal mean absolute loss can grow without bound if even one
    // peak is unbounded; subtraction of their separate ranges is vacuous.
    assert.ok(Number.isFinite(sum[0]) && Number.isFinite(sum[1]));
  }
}
assert.equal(rows.length,84); assert.equal(locations,1008);
for(const s of Object.values(summary)) s.mean_width=s.span_sum/(12*s.worlds);
console.log(JSON.stringify({worlds:rows.length,locations,scans,summary},null,2));
