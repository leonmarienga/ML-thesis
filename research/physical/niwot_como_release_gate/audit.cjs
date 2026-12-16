const assert=require('node:assert/strict'),fs=require('node:fs');
const r=JSON.parse(fs.readFileSync(__dirname+'/result.json','utf8'));
// Work with piecewise absolute-loss differences independently.
const swing=(t,a)=>t<=a?12:t>=a+12?-12:12-2*(t-a);
const supported=(4+3+3+3+3+3)-(1+1+0+1+0+0);
let floor=Infinity,ceil=-Infinity,n=0,win=0,tie=0;
for(let l=8;l<=30;l++)for(let u=8;u<=30;u++){
 const d=supported+swing(l,12)+swing(u,14);floor=Math.min(floor,d);ceil=Math.max(ceil,d);n++;
}
for(let l=16;l<=32;l++)for(let u=18;u<=34;u++){
 const d=supported+swing(l,12)+swing(u,14);win+=d<0;tie+=d===0;
}
assert.equal(r.supported_sae_donor_minus_robust,supported);
assert.equal(r.donor_copy_sae_delta,-8);
assert.deepEqual(r.unknown_truth_sae_delta_bounds,[floor,ceil]);
assert.equal(r.unknown_truth_grid_pairs,n);
assert.equal(r.reference_grid_pairs,289);
assert.equal(r.reference_grid_prefers_donor,win);
assert.equal(r.reference_grid_ties,tie);
assert.equal(r.known_only_alternative_example_delta,38);
console.log('Independent piecewise bounds and grid agree.');
