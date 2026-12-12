import assert from 'node:assert/strict';
import fs from 'node:fs';
const saved=JSON.parse(fs.readFileSync(new URL('./RESULTS.json',import.meta.url)));
const demand=[2,4,4], deadline=[9,14,16];
const d={'01':3,'02':5,'03':6,'12':2,'13':4,'23':2};
const scene={
 nominal:[{},{}],AB_delay:[{'12':3,'21':3},{}],depot_AC_delay:[{'01':1,'03':1},{}],
 AB_closed:[{}, {'12':4,'21':4}],BC_closed:[{}, {'23':4,'32':4}],
 AB_BC_closed:[{}, {'12':4,'21':4,'23':4,'32':4}],CA_delay:[{'31':5},{}],
 BD_closed:[{}, {'20':6}],DB_delay:[{'02':5},{}]
};
const full=Object.keys(scene), design=full.slice(0,3), stress=full.slice(3);
const ascending=(a,b)=>{for(let i=0;i<a.length;i++)if(a[i]!==b[i])return a[i]-b[i];return 0};
const sum=a=>a.reduce((x,y)=>x+y,0);
function cargo(r){return [1,2,3].map(z=>(r[0]===z?r[1]:0)+(r[2]===z?r[3]:0))}
function sim(r,id){
 const [a,u,b,v,reload]=r;
 const path=a===0?[0]:!b?[0,a,0]:reload?[0,a,0,b,0]:[0,a,b,0];
 const times =[0]; const legs=[]; const delivered=[0,0,0];let driving=0;
 let status=a?'returned':'unused';
 for(let i=1;i<path.length;i++){
  const [from,to]=[path[i-1],path[i]],t=times[i-1],j=String(from)+to;
  if(t>=(scene[id][1][j]??Infinity)){legs.push([from,to,t,null,0]);status='interrupted';break}
  const travel=d[[from,to].sort().join('')]+(scene[id][0][j]??0);
  const completion=t+travel+(i===path.length-1?0:1);
  const qty=to && completion<=deadline[to-1]?(to===a?u:v):0;
  if(to)delivered[to-1]+=qty;
  legs.push([from,to,t,completion,qty]);
  times.push(completion);
  driving+=travel;
 }
 if(status==='returned'&&times.at(-1)>20)status='late_return';
 return {delivered,driving,status,legs};
}
const routes=[];
for(let mask=0;mask<1024;mask++){
 // Decode a 2+3+2+2+1 bit enumeration of itinerary candidates.
 const r=[mask&3,(mask>>2)&7,(mask>>5)&3,(mask>>7)&3,(mask>>9)&1];
 if (r[0]===0){if(r.some(q=>q))continue}
 else if(r[1]<1||r[1]>demand[r[0]-1])continue;
 // A fourth crate at the second stop is infeasible: the first has at least one.
 if(!r[2] ? r[3]!==0||r[4]!==0 : r[2]===r[0]||r[3]<1||r[3]>demand[r[2]-1]||r[1]+r[3]>4) continue;

 const nominal=sim(r,'nominal');
 if(ascending(nominal.delivered,cargo(r))!==0||nominal.status==='late_return')continue;
 routes.push(r);
}
routes.sort(ascending);
const indexed=routes.map(r=>({r,manifest:cargo(r),eval:Object.fromEntries(full.map(s=>[s,sim(r,s)]))}));
const counts={},choice={};
function pair(a,b,s){
 const p=a.eval[s],q=b.eval[s],delivered=p.delivered.map((n,i)=>n+q.delivered[i]);
 return {delivered,total:sum(delivered),min4:Math.min(...delivered.map((x,i)=>x*4/demand[i])),vulnerable:delivered[2],
         driving_ticks:p.driving+q.driving,truck_status:[p.status,q.status],legs:[p.legs,q.legs]};
}
for(const action of ['direct','flex']){
 const eligible=indexed.filter(({r})=>action==='flex'||!r[2]||r[4]);
 let count=0;
 const winners=[null,null];
 for(let i=0;i<eligible.length;i++) for(let j=i;j<eligible.length;j++){
  const a=eligible[i],b=eligible[j];
  if(a.manifest.some((v,k)=>v+b.manifest[k]>demand[k]))continue;
  count++;
  const x=design.map(s=>pair(a,b,s)), n=x[0];
  const ranks=[[n.total,n.min4,n.vulnerable,-n.driving_ticks],
               [Math.min(...x.map(z=>z.min4)),Math.min(...x.map(z=>z.total)),sum(x.map(z=>z.total)),sum(x.map(z=>z.vulnerable)),-n.driving_ticks]];
  ranks.forEach((rank,k)=>{
   if(!winners[k]||ascending(rank,winners[k].rank)>0)winners[k]={rank,a,b};
  });
 }
 counts[action]={routes:eligible.length,paired_plans:count};
 winners.forEach(({rank,a,b},k)=>choice[action+'/'+['nominal','robust'][k]]={rank,pair:[a.r,b.r],
       design:Object.fromEntries(design.map(s=>[s,pair(a,b,s)])),
       held:Object.fromEntries(stress.map(s=>[s,pair(a,b,s)]))});
}
const canonical=JSON.parse(JSON.stringify({counts,choice})); // normalizes -0
assert.deepEqual(canonical,saved);
console.log('Exhaustive JS agrees on candidate counts, four optima and all 36 design/stress itinerary ledgers.');
