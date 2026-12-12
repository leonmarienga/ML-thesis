import fs from 'node:fs';
import assert from 'node:assert/strict';
const R=JSON.parse(fs.readFileSync(new URL('RESULTS.json',import.meta.url),'utf8'));
const B=[-2,0,2], fits=['rising','p16','p20','p24','p29'], worlds=[...fits,'slow','late'];
const round=v=>2*Math.floor((v+1)/2), h=(w,x)=>w==='rising'?8*x:w==='slow'?(x<=6?8*x:x+42):w==='late'?Math.min(8*x,136):Math.min(8*x,4*Number(w.slice(1)));
const held=[4,8,14,16,18,21,22], th=[72,152];
let n=0,groups=0;
for(const [probe,x] of [['low',5],['high',15]]){
 const grid=[2,4,6,8,10,12,x];
 const ideal=Object.fromEntries(worlds.map(w=>[w,grid.map((x,i)=>Math.min(h(w,x),i===6?136:48))]));
 for(const regime of ['shared','split'])for(const w of worlds){
  const z=Object.fromEntries(R.methods.map(m=>[m,{calibration_count:0,truth_retained:0,masks:{},
   held_denominator:0,abstentions:0,coverage:0,width_sum_quarters:0,
   alerts:Object.fromEntries(th.map(a=>[a,{ambiguous:0,wrong:0,decisive:0}]))}]));
  for(const a of B)for(const b of B){
   if(regime==='shared'&&a!==b)continue;
   for(let k=0;k<128;k++){
    n++;
    const ob=ideal[w].map((v,i)=>round(v+(i===6?b:a)+(k&(1<<i)?1:-1)));
    const masks={P:0,G:0,I:0};
    fits.forEach((law,l)=>{
     const f=(i,o)=>round(ideal[law][i]+o-1)===ob[i]||round(ideal[law][i]+o+1)===ob[i];
     if(B.some(o=>grid.every((_,i)=>f(i,o))))masks.P|=1<<l;
     if(B.some(o=>grid.slice(0,6).every((_,i)=>f(i,o)))&&B.some(o=>f(6,o)))masks.G|=1<<l;
     if(grid.every((_,i)=>B.some(o=>f(i,o))))masks.I|=1<<l;
    });
    assert.equal(masks.P&masks.G,masks.P);assert.equal(masks.G&masks.I,masks.G);
    for(const [m,s] of Object.entries(z)){
     const mask=masks[m], kept=fits.filter((_,i)=>mask&(1<<i));
     s.calibration_count++;s.truth_retained+=kept.includes(w);s.masks[mask]=(s.masks[mask]||0)+1;
     for(const x of held){
      s.held_denominator++;
      if(!kept.length){s.abstentions++;continue;}
      const values=kept.map(l=>h(l,x)).sort((a,b)=>a-b),lo=values[0],hi=values.at(-1),target=h(w,x);
      s.coverage+=lo<=target&&target<=hi;s.width_sum_quarters+=hi-lo;
      for(const t of th){
       const a=s.alerts[t];
       if(lo<t&&t<=hi)a.ambiguous++;
       else{a.decisive++;a.wrong+=(lo>=t)!==(target>=t);}
      }
     }
    }
   }
  }
  for(const [m,s] of Object.entries(z)){assert.deepEqual(s,R.rows[[probe,regime,w,m].join('/')]);groups++;}
 }
}
assert.equal(n,21504);assert.equal(R.settings,n);assert.equal(groups,84);
console.log('21,504 calibration settings; 64,512 method masks; 84 exact summaries independently verified.');
