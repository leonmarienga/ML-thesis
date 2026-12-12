import fs from 'node:fs';
import assert from 'node:assert/strict';

const prior=JSON.parse(fs.readFileSync(new URL('./RESULTS.json',import.meta.url)));
const nuisance=[-2,0,2];
const lookup=new Map();
const held=[14,16,18,19,21,22,23,25,26,28,30];
const ts=[152,184];
const fitted={linear:x=>8*x,...Object.fromEntries([64,80,96,116].map(n=>['cap'+n,x=>Math.min(8*x,n)]))};
const truths={...fitted,...Object.fromEntries([13,17,20,23,27].map(k=>['bend'+k,x=>Math.min(x,k)*8+2*Math.max(x-k,0)])),
 outside:x=>x<17?8*x:136+12*(x-17)};
const dig=(h,c,b,e)=>Math.trunc((Math.min(h,c)+b+e+1025)/2)*2-1024;
const cap=i=>i===6?208:48;
function measurement(x,c,z,b){
 const key=[x,c,z,b].join();
 if(lookup.has(key))return lookup.get(key);
 let min=Infinity,max=-Infinity;
 for(let v=8*x;v>=0;v--)if(dig(v,c,b,-1)===z||dig(v,c,b,1)===z){min=v;max=Math.max(max,v)}
 const value=min<=max?[min,max]:null;
 lookup.set(key,value);
 return value;
}
const empty=()=>({calibrations:1152,slots:1152*held.length,abstain:0,coverage:0,width_sum_quarters:0,
 thresholds:Object.fromEntries(ts.map(t=>[t,{ambiguous:0,correct:0,wrong:0}]))});
let settings=0;const rows={};
for(const p of [15,24]){
 const xs=[2,4,6,8,10,12,p];
 for(const [name,actual] of Object.entries(truths)){
  const F=empty(),S=empty();
  for(const b0 of nuisance)for(const b1 of nuisance)for(let mask=0;mask<128;mask++){
   settings++;
   const z=xs.map((x,i)=>dig(actual(x),cap(i),i===6?b1:b0,(mask>>i)&1?1:-1));
   const f=[],s=[];
   for(const a0 of nuisance)for(const a1 of nuisance){
    const limits=xs.map((x,i)=>measurement(x,cap(i),z[i],i===6?a1:a0));
    if(limits.some(x=>x===null))continue;
    const observed=[[0,0,0],...xs.map((x,i)=>[x,...limits[i]])];
    // For every target x, constraints impose a lower and upper cone. A
    // consistent domain satisfies those cones at each observation itself.
    const cone=x=>[
     Math.max(...observed.map(([s,l])=>l-8*Math.max(s-x,0))),
     Math.min(...observed.map(([s,,r])=>r+8*Math.max(x-s,0)))];
    if(observed.some(([x])=>{const [lo,hi]=cone(x);return lo>hi}))continue;
    s.push(held.map(cone));
    for(const w of Object.values(fitted))
     if(observed.every(([x,a,b])=>a<=w(x)&&w(x)<=b)) f.push(held.map(x=>[w(x),w(x)]));
   }
   for(const [out,band] of [[F,f],[S,s]]){
    if(!band.length){out.abstain+=held.length;continue}
    held.forEach((x,i)=>{
     const lo=Math.min(...band.map(a=>a[i][0])),hi=Math.max(...band.map(a=>a[i][1]));
     out.coverage+=Number(lo<=actual(x)&&actual(x)<=hi);
     out.width_sum_quarters+=hi-lo;
     ts.forEach(t=>out.thresholds[t][lo<t&&t<=hi?'ambiguous':((lo>=t)===(actual(x)>=t)?'correct':'wrong')]++);
    });
   }
  }
  rows[[p,name,'F'].join('/')]=F;rows[[p,name,'S'].join('/')]=S;
 }
}
assert.deepEqual({settings,rows},prior);
console.log('25,344 uncompressed settings; 44 exact law/design/method ledgers.');
