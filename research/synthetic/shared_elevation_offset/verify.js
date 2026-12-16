// Independent grouped check: convolve the three-valued marginal count polynomials.
const fs=require('node:fs'),assert=require('node:assert/strict');
const s=JSON.parse(fs.readFileSync(process.argv[2]||'results.json'));
let tails=Array.from({length:6},()=>[0,0,0]), total=0, zero;
const choose=[1,6,15,20,15,6,1];
const fac=[1,1,2,6,24,120,720];
for(let low=0;low<=6;low++)for(let mid=0;mid<=6-low;mid++){
  let hi=6-low-mid, w=fac[6]/fac[low]/fac[mid]/fac[hi];total+=w;
  let pp=[1];for(let q of [...Array(low).fill(0),...Array(mid).fill(1),...Array(hi).fill(2)]){
    let next=Array(pp.length+1).fill(0);
    pp.forEach((m,i)=>{next[i]+=m*(3-q);next[i+1]+=m*q;});
    pp=next;
  }
  assert.equal(243*(0+hi+hi+mid),pp.reduce((s,v,k)=>s+k*v,0));
  let local=[];
  for(let k=1;k<=6;k++){
    let a=243*(+(hi>=k)+ +(hi+mid>=k)), b=pp.slice(k).reduce((x,y)=>x+y,0);
    tails[k-1][Math.sign(a-b)+1]+=w;local.push([a,b]);
  }
  if(mid===6){zero=local;for(let k=0;k<=6;k++)assert.equal(pp[k],choose[k]*2**(6-k));}
}
assert.equal(total,s.nominal_profiles);
assert.equal(total*total,s.independent_pairs);
assert.equal(total*6,s.tail_comparisons);
assert.equal(total,s.probability_denominator);
assert.deepEqual(tails,Object.values(s.tail_counts));
assert.deepEqual(zero,s.zero_clearance_tail_units);
console.log('PASS: grouped polynomial and multinomial counts');
