"use strict";
const { readFileSync } = require("node:fs");
const assert=require("node:assert/strict");
function table(n){
  const [h,...d]=readFileSync(n,"utf8").trimEnd().split("\n");
  return d.map(line=>Object.fromEntries(line.split("\t").map((v,i)=>[h.split("\t")[i],v])));
}
const [details, sums]=process.argv.slice(2).map(table);
const by=(rows,keys)=>new Map(rows.map(o=>[keys.map(k=>o[k]).join("|"), o]));
const detail=by(details,["weight","j40","rule","report","route","latent_b_need"]);
const agg=by(sums,["weight","j40","rule"]);
assert.equal(detail.size,1320); assert.equal(agg.size,165);
assert.equal(details.length,detail.size); assert.equal(sums.length,agg.size);
const rational=x=>x.split("/").map(Number).reduce((v,n,i)=>i?v/n:n,0);
const same=(fraction,n,den)=>{
  const [a,b=1]=fraction.split("/").map(Number);
  assert.equal(a*den,n*b, fraction + " != " + n + "/" + den);
};
const W=[["1/4",1],["1/2",2],["1",4]];
const algorithms=["observed_only","overflow","independence","bounded_access","law_informed"];
const plans=[[3,0],[3,1],[2,2],[1,3],[0,4]];
// Enumerate base service pairs in integers with denominator 15 for coverage.
const evaluate=([a,b], open,d) => {
  const g=open?Math.min(b,d):0;
  return [Math.min(5*a,(15/d)*g),a+g];
};
function choose(alg,observed,j,weight){
  if (!observed&&alg==="observed_only") return 0;
  if (!observed&&alg==="overflow") return 1;
  const template=observed?[observed]:[3,5];
  const paths=!observed&&alg==="bounded_access"?[20,40]:
      [!observed&&alg==="law_informed"?60-2*j:30];
  let best=-1, key=-1;
  for(let b=0;b<=4;b++){
    const lower=Math.min(...paths.map(p => template.reduce((s,d)=>{
      const a=evaluate(plans[b],0,d), c=evaluate(plans[b],1,d);
      return s+(40-p)*(4*a[0]+15*weight*a[1])+p*(4*c[0]+15*weight*c[1]);
    },0)));
    if(lower>key){best=b;key=lower;}
  }
  return best;
}
const stable=new Map();
for(const [w,quarters] of W)for(let j=10;j<=20;j++){
  const weights=[j-10,30-j,20-j,j]; // each divided by 40
  assert.equal(weights.reduce((a,b)=>a+b,0),40);
  assert.equal(weights[2]+weights[3],20);
  assert.equal(weights[1]+weights[3],30);
  for(const rule of algorithms){
    const totals=[0,0,0];
    for(const r of [0,1])for(const d of [3,5]){
      const b=choose(rule,r?d:null,j,quarters);
      const sig=[w,rule,r,r?d:"missing"].join("|");
      if(rule!=="law_informed"||r){
        if(stable.has(sig)) assert.equal(stable.get(sig),b);
        stable.set(sig,b);
      }
      const [a]=plans[b]; assert.ok(a+b<=4);
      for(const c of [0,1]){
        const x=detail.get([w,j,rule,r,c,d].join("|")), mass=weights[2*r+c];
        const [cov,vol]=evaluate(plans[b],c,d);
        const u=4*cov+15*quarters*vol;
        same(x.mass,mass,80);
        assert.equal(Number(x.a_sent),a);assert.equal(Number(x.b_sent),b);
        same(x.coverage_floor,cov,15);same(x.useful,vol,1);same(x.utility,u,60);
        totals[0]+=mass*cov;totals[1]+=mass*vol;totals[2]+=mass*u;
      }
    }
    const y=agg.get([w,j,rule].join("|")), hidden=choose(rule,null,j,quarters);
    assert.equal(Number(y.hidden_b_sent),hidden);
    same(y.expected_floor,totals[0],1200);same(y.expected_useful,totals[1],80);same(y.expected_utility,totals[2],4800);
    same(y.missing_closed_mass,weights[0],40);same(y.missing_closed_useful,plans[hidden][0],1);
  }
}
console.log(JSON.stringify({fixture_rows:detail.size,paired_summaries:agg.size,independent:"integer objective, complete policies and outcomes, marginal constraints and information invariance"},null,2));
