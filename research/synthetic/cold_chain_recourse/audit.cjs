const fs=require('node:fs');
const path=require('node:path');
const csv=fs.readFileSync(path.join(__dirname,'worlds.csv'),'utf8');

const actions=Array.from({length:9},(_,k)=>[Math.floor(k/3),k%3]);
const world=csv.trim().split('\n').slice(1).map(r=>r.split(',').slice(1).map(Number));
const law={uniform:[1,1,1,1],aLow_bHigh:[1,0,0,1],aHigh_bLow:[0,1,1,0]};
const partitions={blind:[[0,1,2,3]],demand:[[0,1],[2,3]],demandStock:[[0],[1],[2],[3]]};
function record(early,late,w){
 const [x,y,n,d]=world[w]; const [e,f]=early,[g,h]=late;
 if(g>x||h>y||(g+h)*d>(8-e-f)*n)return null;
 // min((e+g)/(2+x),(f+h)/(2+y)), times the common denominator 15.
 return [8-e-f-g-h,Math.min((e+g)*15/(2+x),(f+h)*15/(2+y))];
}
function factor(early,groups,weights){
 let loss=0,minFair=0,maxFair=0,count=1;
 for(const G of groups){
  let best=Infinity,min=Infinity,max=-Infinity,ties=0;
  for(const a of actions){
   const rr=G.map(w=>record(early,a,w));if(rr.some(r=>!r))continue;
   const l=rr.reduce((s,r,i)=>s+r[0]*weights[G[i]],0), f=rr.reduce((s,r,i)=>s+r[1]*weights[G[i]],0);
   if(l<best){best=l;min=f;max=f;ties=1;}
   else if(l===best){ties++;min=Math.min(min,f);max=Math.max(max,f);}
  }
  loss+=best;minFair+=min;maxFair+=max;count*=ties;
 }
 return {loss,minFair,maxFair,count};
}
function enumerate(early,groups,weights){
 let loss=Infinity,minFair=Infinity,maxFair=-Infinity,count=0;
 function visit(assigned,i){
  if(i<groups.length){for(const a of actions)visit([...assigned,a],i+1);return;}
  let l=0,f=0;
  for(let w=0;w<world.length;w++){
   const [x,y,n,d]=world[w]; const [a,b]=assigned[groups.findIndex(g=>g.includes(w))];
   if(a>x||b>y||a+b>Math.floor((8-early[0]-early[1])*n/d))return;
   const aa=early[0]+a,bb=early[1]+b;
   l+=(8-aa-bb)*weights[w];
   f+=(aa*(2+y)<=bb*(2+x)?aa*(2+y):bb*(2+x))*weights[w];
  }
  if(l<loss){loss=l;minFair=f;maxFair=f;count=1;}
  else if(l===loss){minFair=Math.min(minFair,f);maxFair=Math.max(maxFair,f);count++;}
 }
 visit([],0);return {loss,minFair,maxFair,count};
}
function assert(p){if(!p)throw Error('verification failed');}
assert(record([0,1],[2,0],0)===null && record([0,1],[1,0],0)!==null);
assert(record([2,2],[2,0],1)!==null && record([2,2],[2,0],0)===null);
assert(record([2,2],[2,0],3)===null);
const output=[];
for(const [name,weights] of Object.entries(law)){
 const W=weights.reduce((a,b)=>a+b,0);
 assert((weights[0]+weights[1])*2===W&&(weights[0]+weights[2])*2===W);
 let prior=Infinity;
 for(const [info,groups] of Object.entries(partitions)){
  const cand=actions.map(early=>{
   const a=factor(early,groups,weights),b=enumerate(early,groups,weights);
   assert(JSON.stringify(a)===JSON.stringify(b));return {early,...a};});
  const best=Math.min(...cand.map(x=>x.loss)); assert(best<=prior); prior=best;
  const opt=cand.filter(x=>x.loss===best);
  output.push({law:name,info,shortageNumerator:best,shortageDenominator:W,fairnessNumeratorRange:[Math.min(...opt.map(x=>x.minFair)),Math.max(...opt.map(x=>x.maxFair))],fairnessDenominator:15*W,optimalPolicies:opt.reduce((n,x)=>n+x.count,0),early:opt.map(x=>x.early)});
 }
 const oracle=world.reduce((sum,_,w)=>sum+Math.min(...actions.map(a=>factor(a,[[w]],weights).loss)),0);
 assert(oracle<=prior); output.push({law:name,info:'clairvoyantEarly',shortageNumerator:oracle,shortageDenominator:W});
}
console.log(JSON.stringify(output,null,2));
