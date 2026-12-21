"use strict";
function study(){
 const minutes=[6,5,4,3,3,2,2,1], nominal=[90,80,65,48,44,32,28,8], shifted=[93,86,66,25,22,20,12,2];
 const ids=minutes.map((_,i)=>i);
 const sum=(s,a)=>s.reduce((v,i)=>v+a[i],0);
 const make=(s,b,rule)=>({rule,episodes:s.map(i=>`E${i+1}`),minutes:sum(s,minutes),fits:sum(s,minutes)<=b,nominalHundredths:sum(s,nominal),shiftedHundredths:sum(s,shifted)});
 const sets=Array.from({length:256},(_,mask)=>ids.filter(i=>(1<<i)&mask));
 const rows=[], feats=[];
 for(const b of [8,10,12]){
  const pool=sets.filter(s=>sum(s,minutes)<=b);
  feats.push(pool.length);
  const best=[...pool].sort((x,y)=>sum(y,nominal)-sum(x,nominal)||sum(x,minutes)-sum(y,minutes)||x.join().localeCompare(y.join()))[0];
  const dp=Array(b+1).fill(0);
  for(const j of ids) for(let c=b;c>=minutes[j];c--)dp[c]=Math.max(dp[c],nominal[j]+dp[c-minutes[j]]);
  if(dp[b]!==sum(best,nominal))throw Error("independent optimum");
  const greedy=order=>{const s=[];let rem=b;for(const j of order)if(minutes[j]<=rem){s.push(j);rem-=minutes[j];}return s;};
  const ratio=[...ids].sort((i,j)=>nominal[j]*minutes[i]-nominal[i]*minutes[j]||i-j);
  for(const [rule,s] of [["three_slots",[0,1,2]],["risk_skip",greedy(ids)],["rate_skip",greedy(ratio)],["exact",best]])rows.push({budget:b,...make(s,b,rule)});
 }
 const test=rows.filter(r=>r.budget===10);
 if(test.map(x=>x.nominalHundredths).join()!=="235,155,153,160"||test.map(x=>x.shiftedHundredths).join()!=="245,159,154,131"||test.map(x=>x.fits).join()!=="false,true,true,true")throw Error("fixtures");
 return {inputs:ids.map(i=>({episode:`E${i+1}`,minutes:minutes[i],nominalHundredths:nominal[i],shiftedHundredths:shifted[i]})),feasibleSubsetCounts:feats,rows};
}
console.log(JSON.stringify(study(), null, 2));
