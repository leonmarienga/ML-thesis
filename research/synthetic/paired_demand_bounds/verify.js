// Difference envelopes verified via an independent demand-first reduction.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const hash = require('node:crypto');
const expected = JSON.parse(fs.readFileSync('results.json'));
const rows=[];
let checks=0;
for(let l=2;l<=8;l++)for(let u=l;u<=8;u++)
for(let m=2;m<=8;m++)for(let v=m;v<=8;v++){
  const low=[0,840,840,840,840,840], high=Array(6).fill(0);
  const pairs=new Map();
  for(let a=1;a<6;a++)for(let b=a+1;b<6;b++)pairs.set(a*10+b,[841,-841]);
  for(let x=l;x<=u;x++)for(let y=m;y<=v;y++){
    const s=[0];
    for(let a=1;a<6;a++){
      const xnum=Math.min(a,x), ynum=Math.min(6-a,y);
      const z=xnum*y<=ynum*x? xnum*(840/x) : ynum*(840/y);
      assert(Number.isInteger(z)); s.push(z);
      low[a]=Math.min(low[a],z); high[a]=Math.max(high[a],z);
    }
    for(const [k,d] of pairs){
      const z=s[Math.floor(k/10)]-s[k%10];
      if(z<d[0])d[0]=z; if(z>d[1])d[1]=z;
      checks++;
    }
  }
  for(const [k,d] of pairs){
    const a=Math.floor(k/10), b=k%10;
    rows.push([l,u,m,v,a,b,low[a]-high[b],high[a]-low[b],...d]);
  }
}
assert.equal(rows.length,expected.cells);
assert.equal(checks,expected.state_pair_checks);
assert.equal(rows.filter(r=>r[6]!==r[8]||r[7]!==r[9]).length,expected.narrower);
assert.equal(rows.filter(r=>r[6]<=0&&r[8]>0||r[7]>=0&&r[9]<0).length,expected.additional_strict_directions);
assert.equal(rows.filter(r=>r[6]<0&&r[7]>0&&(r[8]>=0||r[9]<=0)).length,expected.excluded_apparent_reversals);
assert.deepEqual(rows.find(r=>r[8]>0&&r[6]<=0),expected.first_witness);
assert.equal(hash.createHash('sha256').update(JSON.stringify(rows)).digest('hex'), expected.digest);
console.log('PASS: exact independent demand-first reduction');
