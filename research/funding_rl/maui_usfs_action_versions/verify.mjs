import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const rows=read('ACTIONS.json'), summary=read('AUDIT.json');
const byId=Object.fromEntries(rows.map(r=>[r.ifmis_action,r]));
const groups=Map.groupBy(rows,r=>r.stable_assignment);
assert.equal(Object.keys(byId).length,rows.length);
assert.equal(rows.length,summary.forms);
assert.equal(groups.size,summary.assignments);
const count=x=>rows.filter(x).length;
assert.equal(count(x=>x.action_cents===0),summary.zero_delta);
assert.equal(count(x=>x.obligated_date<x.form_printed_clock.slice(0,10)),summary.printed_later);
for(const r of rows){
 const prior=byId[r.previous_ifmis_action];
 if(!r.amendment)assert.equal(r.previous_ifmis_action,null);
 else {
  assert.equal(prior.stable_assignment,r.stable_assignment);
  assert.equal(prior.amendment,r.amendment-1);
  assert.ok(prior.obligated_date<=r.obligated_date);
 }
 assert.equal(r.cumulative_cents-(prior?.cumulative_cents??0),r.action_cents);
}
const leaves=rows.filter(r=>!rows.some(x=>x.previous_ifmis_action===r.ifmis_action));
assert.equal(leaves.length,groups.size);
assert.equal(new Set(leaves.map(r=>r.stable_assignment)).size,groups.size);
const sum=(rr,field)=>rr.reduce((a,r)=>a+r[field],0);
assert.equal(sum(leaves,'cumulative_cents'),summary.max_version_cumulative_cents);
assert.equal(sum(rows,'action_cents'),summary.documented_action_cents);
assert.equal(sum(rows,'cumulative_cents'),summary.naive_all_cumulatives_cents);
assert.equal(sum(rows.filter(x=>x.amendment!==0),'action_cents'),summary.amendment_action_cents);
assert.equal(sum(rows.filter(x=>x.amendment===0),'action_cents'),summary.original_action_cents);
const boundaries={0:'2023-08-10',7:'2023-08-17',21:'2023-08-31',30:'2023-09-09',35:'2023-09-14',49:'2023-09-28',120:'2023-12-08'};
assert.deepEqual(Object.keys(boundaries),Object.keys(summary.cutoff_cents));
for(const [k,d] of Object.entries(boundaries)){
 const latest=[...groups.values()].flatMap(g=>g.filter(r=>r.obligated_date<=d)
   .sort((a,b)=>b.amendment-a.amendment).slice(0,1));
 assert.equal(sum(latest,'cumulative_cents'),summary.cutoff_cents[k]);
}
console.log('15 actions, six chains, seven dated cutoffs; prior-link and telescoping checks passed.');
