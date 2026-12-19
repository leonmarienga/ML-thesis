// No network, outcomes, or model input.
const rows=[
  {
    "date": "2022-09-21",
    "id": "DOC-387449A1",
    "sites": 2498,
    "out": 748,
    "damage": 0,
    "transport": 72,
    "power": 676,
    "backup": 629,
    "printed": 29.9
  },
  {
    "date": "2022-09-23",
    "id": "DOC-387541A1",
    "sites": 2522,
    "out": 614,
    "damage": 5,
    "transport": 77,
    "power": 532,
    "backup": 371,
    "printed": 24.4
  }
];
function verify(rows) {
 const day=date=>Date.parse(date+"T00:00:00-04:00");
 const hour=3600000;
 const delta=(start,end)=>[(end[0]-start[1])/hour,(end[1]-start[0])/hour];
 const span=date=>[day(date),day(date)+24*hour]; // upper endpoint is exclusive
 const fiona=span("2022-09-21"), maria=span("2017-09-20");
 const metrics=rows.map(r=>{
   if(r.out!==r.damage+r.transport+r.power || r.out+r.backup>r.sites) throw Error(r.id);
   const t=day(r.date)+12*hour;
   return {outage_percent:100*r.out/r.sites,power_share_percent:100*r.power/r.out,observed_relative_hours:delta(fiona,[t,t])};
 });
 return {fiona:metrics, maria:{radar:delta(maria,span("2017-09-21")),agency_delivery:delta(maria,span("2017-09-22")),photojournal_date:delta(maria,span("2017-09-26"))}};
}
const result=verify(rows);
if (JSON.stringify(result.fiona.map(x=>x.observed_relative_hours)) !== "[[-12,12],[36,60]]" || JSON.stringify(Object.values(result.maria)) !== "[[0,48],[24,72],[120,168]]" || Math.round(result.fiona[1].outage_percent*10)!==243) throw Error("regression");
console.log(JSON.stringify(result,null,2));
