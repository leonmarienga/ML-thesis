const input={
  "rows": [
    [
      "Ian",
      "2022-09-29",
      "2022-10-25",
      "Initial",
      100,
      30,
      "incident_start"
    ],
    [
      "Ian",
      "2022-10-04",
      "2022-10-25",
      "Amendment 4",
      100,
      30,
      "extension"
    ],
    [
      "Ian",
      "2022-11-28",
      "2023-01-09",
      "Amendment 13",
      100,
      15,
      "extension_through_2022-12-07"
    ],
    [
      "Maria",
      "2017-11-02",
      "2017-11-16",
      "Amendment 5",
      90,
      null,
      "PA_except_previous_100"
    ],
    [
      "Maria",
      "2018-05-23",
      "2018-06-13",
      "Amendment 8",
      100,
      90,
      "emergency_power_restoration_extension"
    ],
    [
      "Maria",
      "2018-05-23",
      "2018-06-13",
      "Amendment 8",
      100,
      120,
      "emergency_temporary_power_and_STEP_extension"
    ]
  ],
  "base": {
    "Ian": "2022-09-29",
    "Maria": "2017-09-20"
  }
};
function check(d) {
 const days=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
 const docs=d.rows.map(([episode,issue,notice,doc,share,days_of_coverage,scope])=>({episode,issue,notice,doc,share,days_of_coverage,scope,issue_days_after_declaration:days(d.base[episode],issue),register_days_after_issue:days(issue,notice)}));
 const ceil=(n,k)=>Math.floor((n+k-1)/k);
 const range=(t,a,b)=>[ceil(t*100,b),ceil(t*100,a)-1];
 const qualifies=(i,t,a,b)=>i*a<t*100&&i*b>=t*100;
 let toy=0;
 for(let t=1;t<=80;t++)for(const [a,b] of [[75,90],[75,100],[90,100]]) {
   const set=[];
   for(let i=0;i<=110;i++)if(qualifies(i,t,a,b))set.push(i);
   const [x,y]=range(t,a,b);
   if(set.length!==Math.max(0,y-x+1)||set.some((v,i)=>v!==x+i))throw Error("range");
   toy++;
 }
 const thresholds=[50000000,200000000,500000000,1000000000];
 const examples=thresholds.map(t=>({
   threshold_usd:t,
   crossings:Object.fromEntries([[75,90],[75,100],[90,100]].map(([a,b])=>{
     const [lo,hi]=range(t,a,b);
     if(!qualifies(lo,t,a,b)||!qualifies(hi,t,a,b)||qualifies(lo-1,t,a,b)||qualifies(hi+1,t,a,b))throw Error("edge");
     return [a+"to"+b,[lo,hi]];
   }))
 }));
 if(docs.slice(0,3).reduce((a,r)=>a+r.days_of_coverage,0)!==75||docs.slice(1).some(r=>r.issue_days_after_declaration<=3))throw Error("timing");
 return {documents:docs,hypothetical_thresholds:examples,enumeration_cells:toy};
}
console.log(JSON.stringify(check(input),null,2));
