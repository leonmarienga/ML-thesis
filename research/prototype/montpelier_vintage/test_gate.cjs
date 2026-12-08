const assert=require("node:assert/strict");
const {feature,admission,instant}=require("./gate.js");
const context={edition:"fixture-issue",context:"fictional",world:"synthetic_test",station:"fictional-site",recipient:"fixture-eoc",cutoff:"2023-07-11T08:00:00Z",allow:["v1","v2"]};
const r={context:"fictional",world:"synthetic_test",edition:"fixture-issue",station:"fictional-site",
  version:"v1",role:"source_observation",unit:"ft",parameter:"00065",sample:"2023-07-11T07:50:00Z",value:"17.25",
  receipt:{kind:"verified_receipt",at:"2023-07-11T07:59:00Z",evidence:"test-clock-only",version:"v1",recipient:"fixture-eoc",world:"synthetic_test",context:"fictional"}};
const patch=(o)=>({...r,receipt:{...r.receipt,...o}});
const trials=[
 [r,context,"eligible"],
 [patch({at:context.cutoff}),context,"eligible"],
 [{...patch({at:context.cutoff}),sample:context.cutoff},context,"eligible"],
 [{...r,sample:"2023-07-11T08:00:01Z"},context,"after_cutoff"],
 [{...r,sample:"2023-07-11T08:00:01+00:00"},context,"unknown_clock"],
 [{...r,sample:"2023-02-30T07:50:00Z"},context,"unknown_clock"],
 [r,{...context,cutoff:"2023-07-11"},"unknown_clock"],
 [{...r,edition:"later-chart"},context,"wrong_version"],
 [{...r,version:"unlisted"},context,"wrong_version"],
 [{...r,role:"archive_observation"},context,"wrong_version"],
 [{...r,unit:"m"},context,"invalid_value"],
 [{...r,value:"NaN"},context,"invalid_value"],
 [{...r,receipt:null},context,"no_exact_receipt"],
 [patch({recipient:"neighbor"}),context,"no_exact_receipt"],
 [patch({version:"v2"}),context,"no_exact_receipt"],
 [patch({world:"historical"}),context,"no_exact_receipt"],
 [patch({context:"other-incident"}),context,"no_exact_receipt"],
 [patch({kind:"issue_time"}),context,"no_exact_receipt"],
 [patch({evidence:""}),context,"no_exact_receipt"],
 [patch({at:"2023-07-11T07:49:59Z"}),context,"invalid_receipt_clock"],
 [patch({at:"2023-07-11T08:00:01Z"}),context,"receipt_after_cutoff"],
 [r,{...context,world:"historical"},"wrong_context"],
 [r,{...context,station:"another-gauge"},"wrong_context"],
];
for(const [a,b,e] of trials) assert.equal(admission(a,b),e);
assert.equal(feature([r],context).value,"17.25");
const r2={...patch({version:"v2"}),version:"v2"};
assert.deepEqual(feature([r,r2],context),{rows:[{version:"v1",code:"eligible"},{version:"v2",code:"eligible"}],code:"unresolved_versions",value:null});
assert.deepEqual(feature([{...r,receipt:null}],context),{rows:[{version:"v1",code:"no_exact_receipt"}],code:"abstain",value:null});
console.log(JSON.stringify({gate:trials.length,syntheticPasses:3,featureStates:3,authenticAdmissions:0}));
