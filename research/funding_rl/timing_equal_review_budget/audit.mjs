import {readFileSync} from 'node:fs';
function audit(input){
 const defs=['fixed_metadata_purged_forward','T0_action_proxy','T72_action_proxy'];
 const [header,...ls]=input.trim().split(/\r?\n/).map(l=>l.split(','));
 if(header.join(',')!=='disasterNumber,fyDeclared,incidentType,event_group,target,actual_band,variant,amount_usd,p_0,p_1,p_2,p_3,p_4,p_5'||ls.length!==3008||ls.some(r=>r.length!==14||!/^(2019|202[0-4])$/.test(r[1])))throw Error('unexpected archive');
 const arms=defs.map(name=>ls.filter(r=>r[6]===name).map(r=>{
  const p=r.slice(8).map(Number);
  if(!/^\d+$/.test(r[0])||!/^[0-5]$/.test(r[5])||r.slice(8).some(s=>!s)||p.some(x=>!Number.isFinite(x)||x<0||x>1)||Math.abs(p.reduce((a,b)=>a+b,0)-1)>1e-8)throw Error('invalid row');
  return {id:+r[0],year:+r[1],pos:+r[5]>=3,score:p[3]+p[4]+p[5],hard:p.indexOf(Math.max(...p))>=3,key:r.slice(0,6).join(',')};
 }));
 const roster=arms[0].map(x=>x.key).sort().join('\n');
 if(arms.some(a=>a.length!==376||new Set(a.map(x=>x.id)).size!==376||a.map(x=>x.key).sort().join('\n')!==roster))throw Error('roster mismatch');
 const chosen=[];
 const results=arms.map((arm,i)=>{
  const pick=new Set();chosen.push(pick);
  const by_year=[2019,2020,2021,2022,2023,2024].map(year=>{
   const a=arm.filter(r=>r.year===year).sort((x,y)=>y.score-x.score||x.id-y.id), quota=Math.ceil(a.length/10), cutoff=a[quota-1].score;
   a.slice(0,quota).forEach(r=>pick.add(r.id));
   const strict=a.filter(r=>r.score>cutoff), ties=a.filter(r=>r.score===cutoff), left=quota-strict.length, tp=strict.filter(r=>r.pos).length, t=ties.filter(r=>r.pos).length;
   return {year,n:a.length,positives:a.filter(r=>r.pos).length,quota,hits:a.slice(0,quota).filter(r=>r.pos).length,cut_tie_straddles:ties.length>left,min:tp+Math.max(0,left-(ties.length-t)),max:tp+Math.min(left,t)};
  });
  return {arm:defs[i],by_year,quota:pick.size,hits:arm.filter(r=>r.pos&&pick.has(r.id)).length,hard_alerts:arm.filter(r=>r.hard).length,hard_hits:arm.filter(r=>r.pos&&r.hard).length};
 });
 function overlap(i,j,kind){
  const other=new Map(arms[j].map(r=>[r.id,r]));
  const ct={both:0,first_only:0,second_only:0,neither:0};
  for(const r of arms[i].filter(r=>r.pos)){
   const [x,y]=kind==='hard'?[r.hard,other.get(r.id).hard]:[chosen[i].has(r.id),chosen[j].has(r.id)];
   ct[x?(y?'both':'first_only'):(y?'second_only':'neither')]++;
  }
  return ct;
 }
 return {n:376,positives:arms[0].filter(r=>r.pos).length,arms:results,paired_positive_overlap:{metadata_to_72h:{hard:overlap(0,2,'hard'),equal_quota:overlap(0,2,'quota')},t0_to_72h:{hard:overlap(1,2,'hard'),equal_quota:overlap(1,2,'quota')}}};
}
if(process.argv.length!==3)throw Error('Usage: node audit.mjs decision_time_matched_predictions.csv');
console.log(JSON.stringify(audit(readFileSync(process.argv[2],'utf8')),null,2));
