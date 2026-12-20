// Independently constructs integer-amplitude triangular pulse arrays.
const fs=require('node:fs');
const assert=require('node:assert/strict');
const read=fs.readFileSync(process.argv[2],'utf8').trim().split('\n').slice(1);
const lines=new Map(read.map(x=>[x.split(',').slice(0,5).join(','),x.split(',').slice(5).map(Number)]));
assert.equal(lines.size,243); assert.equal(read.length, lines.size);
const U=Array(81).fill(50);
for(let k=-9;k<=9;k++) U[24+k]+=100-10*Math.abs(k);
let total=0, primary=[];
for(const l of [1,3,6]) for(const j of [-6,0,6]) for(const a of [0,50,100]){
  const D=Array(81).fill(75);
  for(let u=0;u<70;u++){
    const v=U[u]-50;
    D[u+l]+=0.3*v; D[u+l+1]+=0.6*v; D[u+l+2]+=0.3*v;
  }
  for(let k=-5;k<=5;k++)D[25+l+j+k]+=a/6*(6-Math.abs(k));
  assert(Math.abs(D.reduce((p,v)=>p+v-75,0)-1200-6*a)<1e-8);
  for(const d of [0,1,3]) for(const h of [1,3,6]){
    const sums=[0,0,0,0,0];
    for(let target=8+h;target<=48+h;target++){
      const k=target-h-d, du=U[k]-(U[k-h] ?? 50);
      [D[k],2*D[k]-(D[k-h] ?? 75),D[k]+du,D[k]+du*1.2,D[k]+du*1.44].forEach((p,i)=>{
        sums[i]+=Math.abs(D[target]-Math.max(0,p));
      });total++;
    }
    const [n,...stored]=lines.get([l,j,a,d,h].join(','));
    assert.equal(n,41);
    stored.forEach((m,i)=>assert(Math.abs(m-sums[i]/41)<5.01e-10));
    if(h===3&&d===1&&(a!==0||j===0)) primary.push([l,j,a,...stored]);
  }
}
assert.equal(total,9963);
assert.equal(primary.length,21);
const passes=primary.filter(x=>x[6]+1e-9<Math.min(x[3],x[4]));
console.log(JSON.stringify({rows:lines.size,decisions:total,primaryWins:passes.length,
byLag:[1,3,6].map(l=>passes.filter(x=>x[0]===l).length),
byAmplitude:[0,50,100].map(a=>passes.filter(x=>x[2]===a).length),
firstExample:primary[0],lastExample:primary.at(-1)}));
