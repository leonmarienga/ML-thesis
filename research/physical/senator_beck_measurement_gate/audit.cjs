// Independently enumerate pairs and calendar dates without Python datetime.
const fs=require('fs'),assert=require('node:assert/strict');
const a=JSON.parse(fs.readFileSync(__dirname+'/inputs.json'));
const e=JSON.parse(fs.readFileSync(__dirname+'/result.json'));
const day=(x,y)=>(Date.parse(y)-Date.parse(x))/864e5;
for(const [i,[y,l,r]] of a.paper_calendar_envelopes.entries()){
 const t=day(y+'-01-01',(y+1)+'-01-01'),n=day(y+'-'+l,y+'-'+r)+1;
 assert.deepEqual(e.season_rows[i],{year:y,calendar_days:t,inclusive_span_days:n,outside_span_days:t-n});
}
const [k,z,p]=a.metadata_curve;
const q=h=>k*Math.exp(p*Math.log(h+z));
let max=0,count=0,total=0;
for(let i=0;i<a.fictional_stages_ft.length;i++){
 for(let j=i+1;j<a.fictional_stages_ft.length;j++){
  const x=a.fictional_stages_ft[i],y=a.fictional_stages_ft[j];
  const u=(q(x)+q(y))/2,v=q((x+y)/2);
  assert(u>v);max=Math.max(max,u-v);total++;count+=u>=a.fictional_threshold_cfs&&v<a.fictional_threshold_cfs;
 }
}
assert.equal(e.outside_total,1019);
assert.deepEqual(e.clock_examples,['2012-03-01T07:00:00+00:00','2012-03-01T08:00:00+00:00','2013-01-01T07:00:00+00:00','2011-06-29T08:00:00+00:00']);
assert.equal(e.synthetic_pairs,total);
assert.equal(e.threshold_disagreements,count);
assert(Math.abs(e.max_order_gap_cfs-max)<1e-9);
console.log('Independent calendar and nonlinear transformation checks passed.');
