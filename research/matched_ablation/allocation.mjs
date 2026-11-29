import fs from "node:fs";
function allocationStudy(){
 let seed=20261129;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296;};const normal=()=>Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand());
 const ratios=[.4,.65,.9], noises=[.25,.6], actions=[0,.25,.5,.75,1,1.25,1.5,2],n=24;
 const scenario=(ratio,noise)=>{let cases=Array.from({length:n},()=>{const exposure=Math.exp(7+.85*normal()),severity=rand(),vulnerability=rand(),factor=.7+.65*rand(),estimate=exposure*(.08+.45*severity)*factor;return {estimate,need:estimate*Math.exp(noise*normal()),vulnerability};});return {cases,budget:ratio*n*500};};
 // All policies share the exact same synthetic need estimates and budget; no future observations.
 const state=(c,t,b,initial)=>[Math.min(5,Math.floor(t/n*6)),Math.min(5,Math.floor(b/initial*6)),Math.min(5,Math.floor(c.estimate/500*2)),c.vulnerability>=.65?1:0].join("/");
 const table=new Map(),get=k=>{if(!table.has(k))table.set(k,Array(actions.length).fill(0));return table.get(k);};
 const best=q=>q.indexOf(Math.max(...q));
 function run(s,policy,epsilon=0){
  let remaining=s.budget,served=0,total=0,weighted=0,wt=0,waste=0,late=0,lateNeed=0,high=0,highNeed=0; const steps=[];
  for(let t=0;t<n;t++){const c=s.cases[t],k=state(c,t,remaining,s.budget);let i=policy==="rl"||policy==="train"?(rand()<epsilon?Math.floor(rand()*actions.length):best(table.get(k)||Array(actions.length).fill(0))):4;
   const request=policy==="equal"?s.budget/n:actions[i]*c.estimate;
   const a=Math.min(remaining,request),used=Math.min(a,c.need);remaining-=a;
   const reward=(used-(a-used)*.5)/500; // fixed, same objective used for training and evaluation
   if(policy==="train"){const q=get(k),next=t===n-1?0:Math.max(...get(state(s.cases[t+1],t+1,remaining,s.budget)));q[i]+=.08*(reward+.99*next-q[i]);}
   total+=c.need;served+=used;weighted+=used*(1+c.vulnerability);wt+=c.need*(1+c.vulnerability);waste+=a-used;
   if(t>=18){late+=used;lateNeed+=c.need;}if(c.vulnerability>=.65){high+=used;highNeed+=c.need;}
   if(remaining< -1e-8)throw Error("overspend");steps.push({t,a,remaining});
  }
  return {service:served/total,weighted:weighted/wt,late:late/lateNeed,high:highNeed?high/highNeed:null,waste:waste/s.budget,spent:(s.budget-remaining)/s.budget,objective:(served-.5*waste)/500};
 }
 for(let e=0;e<30000;e++)run(scenario(ratios[e%3],noises[Math.floor(e/3)%2]),"train",Math.max(.05,.8*(1-e/25000)));
 // Distinct random seed for held simulation; Q table frozen during evaluation.
 seed=4192027;
 const cases=[];for(const ratio of ratios)for(const noise of noises)for(let j=0;j<300;j++){const s=scenario(ratio,noise);for(const policy of ["ml_proxy","rl","equal"])cases.push({ratio,noise,j,policy,...run(s,policy)});}
 const metrics=[];for(const ratio of ratios)for(const noise of noises)for(const policy of ["ml_proxy","rl","equal"]){const r=cases.filter(x=>x.ratio===ratio&&x.noise===noise&&x.policy===policy);const m={ratio,noise,policy,n:r.length};for(const k of ["service","weighted","late","high","waste","spent","objective"]){const a=r.map(x=>x[k]).filter(x=>x!==null);m[k]=a.reduce((s,x)=>s+x,0)/a.length;}metrics.push(m);}
 return {metrics,cases,states:table.size,trainingEpisodes:30000,heldEpisodes:1800};
}
const result=allocationStudy();const out=process.argv[2]||"work/matched_allocation";fs.mkdirSync(out,{recursive:true});fs.writeFileSync(out+"/simulation.json",JSON.stringify(result,null,2)+"\n");