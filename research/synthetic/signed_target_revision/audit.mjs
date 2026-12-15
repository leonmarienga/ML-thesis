import fs from 'node:fs';
import assert from 'node:assert/strict';
const saved=JSON.parse(fs.readFileSync(new URL('results.json',import.meta.url)));
const Y=[5,4,6,7,22], u=[6,5,5,6,18],v=[4,3,7,8,27];
const net={row_only:[null,null,null],net_zero_AB:[0,0,null],net_mixed_AB:[2,-1,null],
 net_mixed_C_zero:[2,-1,0],net_mixed_C_plus7:[2,-1,7],contradiction:[8,null,null]};
const modes={episode:[6,[1,1,1,1,2]],declaration:[5,[1,1,1,1,1]],omit_C:[4,[1,1,1,1,0]]};
const val=(s,weights)=>Y.reduce((out,y,i)=>out+weights[i]*(Math.abs(y+s[i]-u[i])-Math.abs(y+s[i]-v[i])),0);
const fraction=s=>{const [a,b=1]=s.split('/').map(Number);return a/b;};
for(const [k,t] of Object.entries(net)){
 const legal=r=>[r[0]+r[1],r[2]+r[3],r[4]].every((x,j)=>t[j]===null||t[j]===x);
 const states=[];
 for(let a=-2;a<=2;a++)for(let b=-1;b<=2;b++)for(let c=-2;c<=1;c++)
 for(let d=-1;d<=2;d++)for(let e=-5;e<=7;e++){
  const r=[a,b,c,d,e]; if(legal(r)) states.push(r);
 }
 const s=saved[k]; assert.equal(states.length,s.states);
 if(!states.length){assert.equal(s.status,'infeasible');continue;}
 const tail=states.map(r=>Y.filter((y,i)=>y+r[i]>=5).length);
 assert.deepEqual(s.count_breakdown_y_ge_5,[Math.min(...tail),Math.max(...tail)]);
 for(const [m,[scale,w]] of Object.entries(modes)){
  const rv=states.map(r=>val(r,w)); const a=s.metrics[m];
  assert.equal(fraction(a.early),val([0,0,0,0,0],w)/scale);
  for(const [end,x] of [['min',Math.min(...rv)],['max',Math.max(...rv)]]){
   const specimen=a[end+'_witness'];
   assert.ok(states.some(r=>r.every((z,i)=>z===specimen[i])));
   assert.equal(fraction(a[end]),x/scale);
   assert.equal(val(specimen,w),x);
  }
 }
}
console.log('Six scenario counts, bounds, witnesses and tail support reproduced in Node.');
