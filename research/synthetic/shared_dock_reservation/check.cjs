const assert = require('node:assert/strict');
const x=require('./ledger.json');
const policies=['edf','fcfs','shortest','hold1','hold2','hold3','hold4','oracle'];
const keys=['v','units','all','a','b','dock_idle_a_waiting'];
const agg=Object.fromEntries(policies.map(p=>[p,Object.fromEntries(keys.map(k=>[k,0]))]));
const pairs=Object.fromEntries(policies.map(p=>[p,{v_gains:0,v_losses:0,unit_gains:0,unit_losses:0}]));
const seen=new Set(), subsets={all:0}, prefix=new Map();
function timeGrid(loads, ix=0, used=0, starts={}){
  if(ix===loads.length) {subsets.all++; return [{...starts}];}
  const [k,r,p,d]=loads[ix], result=timeGrid(loads,ix+1,used,starts);
  for(let s=r;s+p<=d;s++){
    const mask=((1<<p)-1)<<s;
    if(!(used&mask))result.push(...timeGrid(loads,ix+1,used|mask,{...starts,[k]:s}));
  }
  return result;
}
const fraction=(n,d)=>{const gcd=(a,b)=>b?gcd(b,a%b):a; const g=gcd(Math.abs(n),d);
  return d===g?String(n/g):(n/g)+'/'+(d/g)};
for(const w of x.worlds){
 const {arrival:r, duration:p, deadline:d}=w;
 assert([4,5,6].includes(d) && (r===null?p===null:[1,2,3,4,5].includes(r)&&[1,2,3].includes(p)));
 const label=[d,r,p].join(':');assert(!seen.has(label)); seen.add(label);
 const loads=[['A',0,3,8,3],['B',0,1,3,2]];
 if(r!==null) loads.push(['V',r,p,d,2]);
 const value=s=>100*Number('V'in s)+loads.reduce((a,[k,,, ,u])=>a+(k in s?u:0),0);
 const all=timeGrid(loads), best=Math.max(...all.map(value));
 for(const rule of policies){
   let occupied=[], starts={};
   for(let t=0;t<8;t++){
     const queue=loads.filter(([k,a,h,end])=>!(k in starts)&&a<=t&&t+h<=end);
     let chosen;
     if(rule==='oracle'){
       chosen=queue.find(i=>w.scores.oracle.starts[i[0]]===t);
     }else if(!occupied[t]){
       const first=q=>q[0].localeCompare('B')===0?0:(q[0]==='A'?1:2);
       const hold=rule.startsWith('hold')?Number(rule.at(-1)):0;
       const priority=q=>rule==='fcfs'?100*q[1]+q[0].charCodeAt(0):
         rule==='shortest'?100*q[2]+10*q[3]+first(q):
         10*q[3]+first(q);
       if(hold && t>0 && r!==null && r<=t && queue.some(i=>i[0]==='V'))chosen=queue.find(i=>i[0]==='V');
       else if(!(hold && t>0 && t<hold && (r===null||r>t)))chosen=queue.sort((a,b)=>priority(a)-priority(b))[0];
     }
     if(chosen){
       assert(!occupied[t]);
       starts[chosen[0]]=t;
       for(let s=t;s<t+chosen[2];s++)occupied[s]=true;
     }
     if(rule!=='oracle'){
       const info=[rule,d,t,r!==null&&r<=t?r:'?',r!==null&&r<=t?p:'?'].join(':');
       const decision=chosen?.[0]??'-';
       if(prefix.has(info))assert.equal(decision,prefix.get(info)); else prefix.set(info,decision);
     }
   }
   const v=Number('V'in starts), a=Number('A'in starts), b=Number('B'in starts);
   const out={starts,v,a,b,units:3*a+2*b+2*v,all:a*b*v,
     dock_idle_a_waiting:[0,1,2,3,4,5].filter(t=>!occupied[t]&&(!a||t<starts.A)).length};
   assert.deepEqual(out,w.scores[rule],label+':'+rule);
   for(const k of keys)agg[rule][k]+=out[k];
   for(const k of ['v','units']){
     const suffix=out[k]>w.scores.edf[k]?'gains':out[k]<w.scores.edf[k]?'losses':null;
     if(suffix)pairs[rule][(k==='units'?'unit':k)+'_'+suffix]++;
   }
   if(rule==='oracle'){
     assert.equal(value(starts),best);
     assert(all.some(s=>Object.keys(s).length===Object.keys(starts).length&&Object.entries(starts).every(([k,t])=>s[k]===t)));
   }
 }
}
assert.equal(seen.size,48);assert.deepEqual(agg,x.summary);assert.deepEqual(pairs,x.pairs);
for(let q=0;q<=4;q++)for(const rule of policies.filter(p=>p!=='oracle'))for(const k of ['v','units','all']){
 const delta = noshow=>x.worlds.filter(w=>(w.arrival===null)===noshow).reduce((a,w)=>a+w.scores[rule][k]-w.scores.edf[k],0);
 assert.equal(x.contrasts[fraction(q,4)][rule][k],fraction((4-q)*delta(false)+15*q*delta(true),180));
}
console.log(JSON.stringify({worlds:seen.size,policy_cells:seen.size*policies.length,feasible_grid_schedules:subsets.all,unique_online_prefixes:prefix.size,exact_reweight_cells:5*7*3}));
