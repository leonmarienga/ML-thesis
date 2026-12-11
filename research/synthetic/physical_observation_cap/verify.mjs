import assert from 'node:assert/strict';
import fs from 'node:fs';
const ledger=fs.readFileSync("LEDGER.csv","utf8").trimEnd().split("\n").slice(1).map(x=>x.split(","));
const summary=JSON.parse(fs.readFileSync("RESULTS.json"));
const formulas=new Map(Object.entries({
 rising:x=>2*x,p16:x=>Math.min(2*x,16),p20:x=>Math.min(2*x,20),p24:x=>Math.min(2*x,24),
 slow_after_6:x=>x>6?12+(x-6)/4:2*x,
}));
const roster=[1,3,7,9,11,13,17,19,20];
const got=new Set(), cases={};
for(const [world,design,xi,truth,selected,lo,hi,p,d,s] of ledger){
 const x=+xi, val=(v)=>{const[a,b=1]=v.split('/');return +a/+b/4};
 assert(roster.includes(x)&&formulas.has(world)&&["base","low","high"].includes(design));
 const key=world+design+x; assert(!got.has(key)); got.add(key);
 const y=formulas.get(world)(x);assert.equal(val(truth),y);
 const keep=design==="high" ? (world==="slow_after_6"?[]:[world]) : ["rising","p16","p20","p24"];
 assert.deepEqual(selected?selected.split("|"):[],keep);
 assert.equal(val(s),2*x);
 const cal=[2,4,6,8,10,12].map(a=>[a,Math.min(12,2*a)]);
 if(design!=="base"){const a=design==="high"?15:5;cal.push([a,Math.min(26,formulas.get(world)(a))]);}
 const expected=x*(cal.reduce((a,[b,c])=>a+b*c,0)/cal.reduce((a,[b,c])=>a+b*b,0));
 assert(Math.abs(val(d)-expected)<1e-12);
 const k=design+"/"+(world==="slow_after_6"?"omitted":"in_family");
 const z=cases[k]??={n:0,available:0,covered_count:0,ambiguous:0,decisive_wrong:0,mean_width:0,midpoint_mae:0,direct_mae:0,synthetic_mae:0};
 z.n++;z.direct_mae+=Math.abs(y-val(d));z.synthetic_mae+=Math.abs(y-val(s));
 if(!keep.length){assert.equal(lo+hi+p,"");continue;}
 const c=keep.map(w=>formulas.get(w)(x)), L=Math.min(...c), H=Math.max(...c);
 assert.equal(val(lo),L);assert.equal(val(hi),H);assert.equal(val(p),(L+H)/2);
 z.available++;z.covered_count+=(L<=y&&y<=H);z.mean_width+=H-L;z.midpoint_mae+=Math.abs(y-val(p));
 if(L<18&&H>=18)z.ambiguous++;else if((L>=18)!==(y>=18))z.decisive_wrong++;
}
assert.equal(got.size,135);
for(const [k,z] of Object.entries(cases)){
 const [d,w]=k.split("/");
 for(const v of ["direct_mae","synthetic_mae"])z[v]=+(z[v]/z.n).toFixed(6);
 for(const v of ["mean_width","midpoint_mae"])z[v]=z.available?+(z[v]/z.available).toFixed(6):null;
 assert.deepEqual(summary[d][w],z);
}
console.log("135 paired design/world/test rows and all six summaries independently verified");
