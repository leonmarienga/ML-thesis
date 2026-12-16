const assert=require('node:assert/strict'),{createHash}=require('node:crypto'), got=require('./results.json');
assert.deepEqual(got.map(({bays,service})=>[bays,service]),[[5,5],[1,5],[5,20]]);
for(const {bays,service,...expected} of got){
 const queue=[], ledger=[], busy=Array(bays).fill(0), hist=new Map();
 for(let t=0;t<=6000;t++){
   const arrivals=({0:300,60:299,1440:1})[t]||0;
   for(let i=0;i<arrivals;i++)queue.push(t);
   for(let i=0;queue.length&&i<bays;i++)if(busy[i]<=t){
     const r=queue.shift(), w=t-r;
     busy[i]=t+service;ledger.push([r,t,busy[i]]);hist.set(w,(hist.get(w)||0)+1);
   }
 }
 const q=rank=>{for(const [w,n] of [...hist].sort((a,b)=>a[0]-b[0])){
   rank-=n;if(rank<=0)return w;
 }};
 const over=n=>[...hist].reduce((s,[w,count])=>s+(w>n?count:0),0);
 assert.deepEqual(expected,{staff:5,arrivals:ledger.length,first_end:ledger[0][2],last_end:ledger.at(-1)[2],
 median:q(300),p95:q(570),over120:over(120),over360:over(360),
 sha256:createHash('sha256').update(JSON.stringify(ledger)).digest('hex')});
}
console.log('3 fictional worlds, all 1800 FIFO row digests and 21 aggregate checks matched');
