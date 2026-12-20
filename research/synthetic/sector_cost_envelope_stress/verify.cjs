const fs=require('node:fs');
function analyze(d){
const methods=["pooled","by_sector","by_sector_stress"];
const rows=[];
for(const [m,x] of d.mixes.entries()){
 const dot=y=>y.reduce((s,v,i)=>s+v*x[i],0);
 const sourceBounds=[Math.min(...d.calibration.flat()),Math.max(...d.calibration.flat())];
 const pooled=sourceBounds.map(n=>n*x.reduce((a,b)=>a+b,0));
 const sect=[dot(d.calibration.map(y=>Math.min(...y))),dot(d.calibration.map(y=>Math.max(...y)))];
 const N=x.reduce((a,b)=>a+b,0);
 const stress=[sect[0]-10*N,sect[1]+10*N];
 const single=d.calibration.flat().map(z=>x.map(()=>z));
 const local=[];
 for(const a of d.calibration[0])for(const b of d.calibration[1])for(const c of d.calibration[2])local.push([a,b,c]);
 for(const [i,c] of [single,local,local.flatMap(v=>[-10,0,10].map(q=>v.map(z=>z+q)))].entries()){
  const vals=c.map(dot), v=[pooled,sect,stress][i];
  if(v[0]!==Math.min(...vals)||v[1]!==Math.max(...vals))throw Error("enumeration failed");
 }
 for(const q of d.testOffsets)for(const rank of d.testSharedRanks){
  const truth=dot(d.calibration.map(y=>y[rank]+q));
  rows.push({mix:m+1,offset:q,rank,truth,...Object.fromEntries([pooled,sect,stress].map(([lo,hi],i)=>[methods[i],{lo,hi,hit:lo<=truth&&truth<=hi}]))});
 }
}
return rows;
}
const load=p=>JSON.parse(fs.readFileSync(p,'utf8'));
require('node:assert/strict').deepEqual(analyze(load('DESIGN.json')),load('RESULTS.json'));
