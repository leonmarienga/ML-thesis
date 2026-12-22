// Fictional two-hour grid; assumes a qualified pilot, permitted geometry and weather.
const rows=[];
for(const tugs of [1,2,3,4]) for(const duration of [1,2]) {
 const horizon=2;
 const jobs=Array.from({length:horizon-duration+1},(_,i)=>i);
 const solve=(escort,allowParallel)=>{
  let best=0;
  for(let m=0;m<(1<<(jobs.length*2));m++){
   const trips=jobs.flatMap(i=>[i,i]).filter((_,i)=>m&(1<<i));
   const ok=Array.from({length:horizon},(_,slot)=>trips.filter(i=>i<=slot&&slot<i+duration).length)
    .every(load=>load*escort<=tugs&&(allowParallel||load<=1));
   if(ok)best=Math.max(best,trips.length);
  }
  return best;
 };
 const limited=solve(2,false), restoredConservative=solve(1,false);
 if(limited!==(tugs>=2?Math.floor(horizon/duration):0)||restoredConservative!==Math.floor(horizon/duration))throw Error('closed-form disagreement');
 rows.push({tugs,duration,limited,restoredConservative});
}
if((2*24+20)-8!==60)throw Error('closure span');
console.log(JSON.stringify({closureClockHours:60,rows,scenarioScope:'fictional fixed scheduling, not observed throughput'},null,2));
