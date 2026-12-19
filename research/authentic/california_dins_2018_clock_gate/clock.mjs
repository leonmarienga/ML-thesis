import fs from 'node:fs';
const d=JSON.parse(fs.readFileSync(new URL('./records.json',import.meta.url),'utf8'));
const calc=({declLocal,asOf,earlyBrief,reported})=>{
 const start=Date.parse(declLocal), end=start+86400000, obs=Date.parse(asOf), brief=Date.parse(earlyBrief);
 if(![start,obs,brief].every(Number.isFinite)) throw Error("bad dates");
 return {assessment_hours_possible:[(obs-end)/3600000,(obs-start)/3600000],
       briefing_earliest_hours_after_declaration:(brief-end)/3600000,
       woolsey_later_count_disagreement:reported.woolsey.incident_destroyed-reported.woolsey.redbook_destroyed,
       exposure_ranks_woolsey_higher:reported.woolsey.population_exposed>reported.camp.population_exposed,
       later_destruction_ranks_camp_higher:reported.camp.incident_destroyed>reported.woolsey.incident_destroyed};
};
const z=calc(d);
if(z.assessment_hours_possible[0]>=72||z.assessment_hours_possible[1]<=72||z.briefing_earliest_hours_after_declaration!==72||z.woolsey_later_count_disagreement!==458||!z.later_destruction_ranks_camp_higher||!z.exposure_ranks_woolsey_higher) throw Error('check disagrees');
console.log(JSON.stringify(z,null,2));
