function run(){
 const rows=[];
 for(const prior of [20,50,80])for(const detourWhenMainClosed of [20,60,90])for(const reliability of [55,75,95])for(const horizon of [1,2,3]){
  const worlds=[];
  for(const m of [0,1])for(const d of [0,1])for(const sig of [0,1]){
   const b=m?90:detourWhenMainClosed;
   worlds.push({m,d,sig,w:(m?prior:100-prior)*(d?b:100-b)*(sig===m?reliability:100-reliability)});
  }
  if(worlds.reduce((s,x)=>s+x.w,0)!==1000000)throw Error('weight');
  const routes=['M','D'];
  const onTime=(x,route,wait)=>(route==='M'?x.m:x.d) && wait+(route==='M'?1:2)<=horizon;
  const sum=(fn)=>worlds.reduce((s,w)=>s+(fn(w)?w.w:0),0);
  const direct=routes.map(r=>sum(w=>onTime(w,r,0)));
  const wait=routes.flatMap(r0=>routes.map(r1=>({rule:r0+r1,score:sum(w=>onTime(w,w.sig?r1:r0,1))})));
  const best=Math.max(...direct), informed=Math.max(...wait.map(x=>x.score));
  // Independent check: optimize the two unnormalized joint-success terms separately.
  const by=s=>{const successMain=(horizon>=2?prior*(s?reliability:100-reliability)*100:0);
   const successDetour=horizon>=3?prior*90*(s?reliability:100-reliability)+(100-prior)*detourWhenMainClosed*(s?100-reliability:reliability):0;
   return Math.max(successMain,successDetour);
  };
  if(informed!==by(0)+by(1))throw Error('independent check');
  rows.push({prior,detourWhenMainClosed,reliability,horizon,direct,wait,best,informed,delta:informed-best});
 }
 const summary=[1,2,3].map(h=>{const v=rows.filter(x=>x.horizon===h);
 const ds=v.map(x=>x.delta);return {h,win:ds.filter(x=>x>0).length,tie:ds.filter(x=>!x).length,lose:ds.filter(x=>x<0).length,min:Math.min(...ds),max:Math.max(...ds)};});
 return {denominator:1000000,summary,rows};
}
console.log(JSON.stringify(run(),null,2));
