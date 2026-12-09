import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const {ledger:L,analysis:A}=JSON.parse(readFileSync(process.argv[2]??'RESULTS.json','utf8'));
const scale=960000; // exact per-case rational ticks for frozen cards
function score(c,q){
  const [need,stock,route,handling,bp]=c;
  if(q.some((v,j)=>!Number.isInteger(v)||v<0||v>route[j]||bp[j]*v>10000*need[j])||q[0]+q[1]>Math.min(stock,handling))return null;
  const ratios=q.map((v,j)=>v*bp[j]*scale/(10000*need[j]));
  assert(ratios.every(Number.isInteger));
  return [Math.min(...ratios),q[0]*bp[0]+q[1]*bp[1],-q[0]-q[1],-q[0],-q[1]];
}
const dominates=(v,w)=>{for(let i=0;i<v.length;i++){if(v[i]!==w[i])return v[i]>w[i];}return false;};
function planner(c){
  let q0=[0,0], best=score(c,q0);
  for(let y=0;y<=c[2][1];y++)for(let x=0;x<=c[2][0];x++){
    const q=[x,y], s=score(c,q);
    if(s&&dominates(s,best)){q0=q;best=s;}
  }
  return q0;
}
const rational = x=>{const [p,q='1']=x.split('/');return [+p,+q];};
const equals=(numer,den,text)=>{const [p,q]=rational(text);assert.equal(numer*q,den*p);};
const roster=['adopt0','adopt1','unchanged','alternative'], base=[[1,1],[0,2],[2,0],[1,1]], order=['AB','BA','CD','DC'];
const key=(b,t,p)=>`${b}/${t}/${p}`, data=new Map();
let sumD=0, aiMean=0;
for(const r of L.rows){
  const t=roster.indexOf(r.type), p=r.position, b=r.block, c=L.cards[r.case];
  assert.equal(order[b][p],r.case); assert.deepEqual(r.ai,planner(c)); assert.deepEqual(r.u,base[t]);
  assert.deepEqual(r.h,t<2?r.ai:t===2?r.u:[0,2]);
  const u0=score(c,r.u)[0], h0=score(c,r.h)[0], a0=score(c,r.ai)[0];
  [[u0,r.u_score],[h0,r.h_score],[a0,r.ai_score]].forEach(([s,v])=>equals(s,scale,v));
  const k=key(b,t,p); assert(!data.has(k));data.set(k,[u0,h0]); sumD+=h0-u0;aiMean+=a0;
}
assert.equal(data.size,32);equals(sumD,32*scale,A.direct);equals(aiMean,32*scale,A.ai_descriptive_mean);
const six=[3,5,6,9,10,12], nt=six.length**4;
for(const [world,mask] of Object.entries(L.carry_masks)){
  const total=[0,0,0], lower=[Infinity,Infinity,Infinity], upper=[-Infinity,-Infinity,-Infinity];
  let carry=0;
  for(let k=0;k<nt;k++){
    const values=[0,0,0];let z=k;
    for(let b=0;b<4;b++){
      const bits=six[z%6]; z=Math.floor(z/6);
      for(let t=0;t<4;t++){
        const [u,h]=data.get(key(b,t,0)),[v,j]=data.get(key(b,t,1));
        const pp=mask.includes(roster[t])?(world==='adverse'?0:j):v;
        if(k===0)carry+=pp-v;
        const treat=!!(bits&(1<<t));
        values[2]+=treat?h:-u;
        values[0]+=treat?h+j:-u-v;
        values[1]+=treat?h-pp:j-u;
      }
    }
    values.forEach((v,i)=>{total[i]+=v;lower[i]=Math.min(lower[i],v);upper[i]=Math.max(upper[i],v);});
  }
  equals(carry,16*scale,A.summary[world].second_carry);
  assert.equal(total[0],(sumD*nt)/2);
  assert.equal(total[1],(sumD-carry)*nt/2);
  ['parallel','crossover','first_period'].forEach((n,i)=>{
    const [lo,mid,hi]=A.summary[world][n], den=(i===2?8:16)*scale;
    equals(lower[i],den,lo);equals(total[i],den*nt,mid);equals(upper[i],den,hi);
  });
}
assert.equal(nt,A.assignments);
console.log(`Verified ${L.rows.length} score rows, ${nt} balanced assignments × ${Object.keys(L.carry_masks).length} carryover worlds.`);
