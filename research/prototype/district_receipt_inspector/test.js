"use strict";
const assert=require("node:assert/strict"),{audit,PARTS,QUOTA}=require("./inspector.js");
const counts={Guaranteed:0,Infeasible:0,Unresolved:0};
for(const stock of [6,8,10])for(const b of [0,1,2])for(const [part,g] of Object.entries(PARTS)){
 const seen=new Map();
 for(let a=0;a<=8;a++)for(let k=0;k<=b;k++)for(let c=0;c<=4;c++)if(a+k+c<=stock){
   const x=[a,k,c],key=g.map(g=>g.reduce((s,i)=>s+x[i],0)).join(",");
   if(!seen.has(key))seen.set(key,[]);
   seen.get(key).push(x);
 }
 for(let p=0;p<=12;p++)for(let q=0;q<=12;q++){
   const plan=seen.get([p,q].join(",")),out=audit(part,stock,b,[p,q]);
   if(!plan){assert.equal(out,null);continue;}
   const checks=plan.map(x=>x.every((n,i)=>n>=QUOTA[i]));
   const expected=checks.every(Boolean)?"Guaranteed":checks.some(Boolean)?"Unresolved":"Infeasible";
   assert.equal(out.status,expected);
   for(let i=0;i<3;i++){assert.equal(out.lo[i],Math.min(...plan.map(x=>x[i])));assert.equal(out.hi[i],Math.max(...plan.map(x=>x[i])));}
   counts[expected]++;
 }
}
assert.deepEqual(counts,{Guaranteed:1,Infeasible:636,Unresolved:13});
console.log("650 valid receipt cells and 2392 invalid fixture combinations verified against enumeration.");
