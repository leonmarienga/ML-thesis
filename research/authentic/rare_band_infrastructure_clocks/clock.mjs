import fs from 'node:fs';
const rows = JSON.parse(fs.readFileSync(new URL('./records.json',import.meta.url),'utf8'));
const run=(rows)=>rows.map(([dr,event,date,tz,stamp,asof])=>{
const d=Date.parse(date+"T00:00:00"+tz),t=Date.parse(stamp),h=(t-d)/3600000;
if (!Number.isFinite(h)|| (asof&&Date.parse(asof)>t))throw Error(dr);
return {dr,nominal_hours_after_declaration_range:[h-24,h],declare:h<0?"before_all":h>=24?"after_all":"ambiguous",plus72:h<=72?"before_all":h>=96?"after_all":"ambiguous"};
});
const r=run(rows);
if (JSON.stringify(r.map(x=>x.declare))!==JSON.stringify(['after_all','after_all','before_all','ambiguous','ambiguous','after_all'])|| !r.every(x=>x.plus72==='before_all')) throw Error('Unexpected gate');
console.log(JSON.stringify(r,null,2));
