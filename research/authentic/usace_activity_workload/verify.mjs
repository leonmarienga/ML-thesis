import fs from 'node:fs';
function check(d) {
 const x=d.observations;
 const counts={debris:2,grid:2,power:5,roofing:4,housing:3};
 const eligible=(r,cut)=>Boolean(r.assignment_id&&r.observation_day&&r.observation_day<=cut&&r.received_at&&r.received_at<=cut&&["measured_required","initial_approved_plan"].includes(r.stage));
 if(x.length!==16||Object.entries(counts).some(([k,n])=>x.filter(r=>r.activity===k).length!==n)||
 x.some(r=>!d.sources[r.source]||r.value<=0||r.assignment_id!==null||r.received_at!==null||eligible(r,"2018-12-31")))throw Error("unexpected evidence");
 const good={assignment_id:"fictional",received_at:"2017-09-22",observation_day:"2017-09-21",stage:"measured_required"};
 const cut="2017-09-23";
 if(!eligible(good,cut)||eligible({...good,received_at:"2017-09-24"},cut)||eligible({...good,observation_day:"2017-09-24"},cut))throw Error("clock test");
 const stages=[...new Set(x.map(r=>r.stage))];
 if(stages.some(stage=>eligible({...good,stage},cut)))throw Error("stage substitution");
 return {counts,rows:x.length,admissible:0,stage_substitutions_rejected:stages.length,clock_rejections:2};
}
console.log(JSON.stringify(check(JSON.parse(fs.readFileSync(new URL('evidence.json',import.meta.url),'utf8')))));
