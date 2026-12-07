"use strict";
// Second implementation: exact integer stage, timestamp sets, and complete grid check.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const crypto = require("node:crypto");
const path = require("node:path");
const [root, receiptPath, primaryPath, gridPath, warningPath, offgridPath] = process.argv.slice(2);
const json = n => JSON.parse(fs.readFileSync(n));
const digest = n => crypto.createHash("sha256").update(fs.readFileSync(n)).digest("hex");
const receipt = json(receiptPath), result = json(primaryPath);
assert.equal(receipt.frozen_warning_commit,"328e85330dd20b8a656c29e3e327759bdd0f678f");
assert.equal(receipt.warning_receipt_sha256,digest(warningPath));
const s=Date.parse("2021-11-13T00:00:00Z"),e=Date.parse("2021-11-19T00:00:00Z");
const lo=s-2*86400000, hi=e+2*86400000, tick=1800000;
const units = x => {
  const m=/^(-?)(\d+)(?:\.(\d{1,6}))?$/.exec(x); assert.ok(m,x);
  return (m[1] ? -1 : 1) * (Number(m[2])*1e6+Number((m[3]||"").padEnd(6,"0")));
};
const records=new Map(), ids=new Set(); let raw=0, duplicates=0, prior=lo;
for (const [i, r] of receipt.partitions.entries()){
  assert.equal(r.status,"preserved");
  assert.equal(r.name,`stage-${String(i+1).padStart(2,"0")}`);
  assert.equal(Date.parse(r.start),prior);
  const stop=Date.parse(r.end);
  assert.equal(stop,Math.min(prior+86400000,hi));
  const name=path.join(root,r.name);
  assert.equal(digest(name+".json"),r.sha256);
  assert.equal(digest(name+".headers"),r.headers_sha256);
  assert.match(fs.readFileSync(name+".headers","utf8"),/HTTP\/(?:1\.1|2) 200\b/m);
  const doc=json(name+".json");
  assert.equal(doc.features.length,r.returned);
  assert.equal(doc.numberReturned,r.returned);
  assert.ok(r.returned<1000&&!doc.links.some(x=>x.rel==="next"));
  for(const {properties:p} of doc.features) {
    ++raw;
    assert.equal(p.monitoring_location_id,"USGS-12200500");
    assert.equal(p.parameter_code,"00065");
    assert.equal(p.statistic_id,"00011");
    assert.equal(p.unit_of_measure,"ft");
    ids.add(p.time_series_id);
    assert.match(p.time,/(Z|\+00:00)$/);
    const t=Date.parse(p.time);
    assert.ok(prior<=t&&t<=stop);
    const row=[units(p.value),p.approval_status,p.qualifier,p.last_modified,p.method_category];
    if(records.has(t)){assert.ok(t===prior||t===stop);assert.deepEqual(records.get(t),row);++duplicates;}
    else records.set(t,row);
  }
  prior=stop;
}
assert.equal(prior,hi);assert.equal(receipt.partitions.length,10);assert.equal(ids.size,1);
assert.deepEqual([...ids],result.series);
assert.equal(result.input_coverage.certified_partitions,10);
assert.equal(result.input_coverage.raw_rows,raw);
assert.equal(result.input_coverage.exact_duplicate_boundary_rows,duplicates);
assert.equal(result.analytic_stage_ft,"28.0");
const admitted = new Map([...records].filter(([,r])=>r[1]==="Approved"&&r[2]===null).map(([t,r])=>[t,r[0]]));
const summary = (onGrid,main) => {
  const rows=[...admitted].filter(([t])=>(t%tick===0)===onGrid&&(!main||(s<=t&&t<e))).sort((a,b)=>a[0]-b[0]);
  const maximum=rows.length?Math.max(...rows.map(([,value])=>value)):null;
  return {count:rows.length,above:rows.filter(([,v])=>v>=28000000).length,maximum,
          at:rows.filter(([,v])=>v===maximum).map(([t])=>t)};
};
for(const [k,g,m] of [["index_30m",true,true],["index_off_grid",false,true],["padded_30m",true,false],["padded_off_grid",false,false]]) {
  const p=result[k], q=summary(g,m);
  assert.deepEqual({count:p.approved_samples,above:p.at_or_above,maximum:p.peak_ft===null?null:units(p.peak_ft),
                    at:p.peak_times.map(v=>Date.parse(v))},q);
}
const lines=fs.readFileSync(gridPath,"utf8").trimEnd().split("\n");
assert.equal(lines.shift(),"utc\tscope\tvalue_ft\tstatus");
assert.equal(lines.length,481);
for(const [i,line] of lines.entries()){
  const [when,scope,value,status]=line.split("\t"), t=lo+i*tick;
  assert.equal(Date.parse(when),t);
  assert.equal(scope,s<=t&&t<e?"index":"pad");
  assert.equal(status,admitted.has(t)?"accepted":records.has(t)?"excluded":"missing");
  if(admitted.has(t)) assert.equal(units(value),admitted.get(t));
  else assert.equal(value,"");
}
const iso = t => new Date(t).toISOString().replace(".000Z","+00:00");
const offLines=fs.readFileSync(offgridPath,"utf8").trimEnd().split("\n");
assert.equal(offLines.shift(),"utc\tscope\tvalue_ft");
const expectedOff=[...admitted].filter(([t])=>t%tick!==0).sort((x,y)=>x[0]-y[0]);
assert.equal(offLines.length,expectedOff.length);
for(const [i,line] of offLines.entries()){
  const [when,scope,value]=line.split("\t"), [t,v]=expectedOff[i];
  assert.equal(Date.parse(when),t);
  assert.equal(scope,s<=t&&t<e?"index":"pad");
  assert.equal(units(value),v);
}

const intervals = [];
let gapStart=null;
for(let t=s;t<=e;t+=tick){
  if(t<e&&!admitted.has(t)){if(gapStart===null) gapStart=t;}
  else if(gapStart!==null){intervals.push([iso(gapStart),iso(t-tick),(t-gapStart)/tick]);gapStart=null;}
}
assert.deepEqual(result.index_30m_gap_runs,intervals);
const runs=[];
let begin=null;
const below=t=>admitted.has(t)&&admitted.get(t)<28000000;
for(let t=lo;t<=hi+tick;t+=tick){
  if(t<=hi&&admitted.get(t)>=28000000){if(begin===null) begin=t;}
  else if(begin!==null){
    const last=t-tick;
    if(last>=s&&begin<e) runs.push({samples:(t-begin)/tick,first:iso(begin),last:iso(last),
         entry_bracket:below(begin-tick)?[iso(begin-tick),iso(begin)]:null,
         exit_bracket:below(t)?[iso(last),iso(t)]:null,touches_padding:begin<s||last>=e});
    begin=null;
  }
}
assert.deepEqual(result.index_30m_sampled_runs,runs);
const native=[...admitted].sort((a,b)=>a[0]-b[0]), counts={}, rise=[], fall=[], censored=[];
const include=t=>s<=t&&t<e;
const excluded=[...records].filter(([t])=>!admitted.has(t)).sort((a,b)=>a[0]-b[0])
    .map(([t,r])=>({utc:iso(t),approval_status:r[1],qualifier:r[2]}));
assert.deepEqual(result.excluded_records,excluded);
const longGaps=[];
for(let i=0;i<native.length;i++){
  const [t,v]=native[i];const u=i?native[i-1][0]:null, q=i?native[i-1][1]:null;
  if(include(t)&&v>=28000000&&(u===null||t-u>tick)) censored.push(iso(t));
  if(u===null)continue;
  const d=(t-u)/1000;counts[d]=(counts[d]||0)+1;
  if(t-u>tick){longGaps.push([iso(u),iso(t),d]);continue;}
  if(include(t)&&q<28000000&&v>=28000000) rise.push([u,q,t,v]);
  if(include(u)&&q>=28000000&&v<28000000) fall.push([u,q,t,v]);
}
const norm=rows=>rows.map(([a,b,c,d])=>[Date.parse(a),units(b),Date.parse(c),units(d)]);
assert.deepEqual(result.native_spacing_seconds,counts);
assert.deepEqual(result.native_long_gaps,longGaps);
assert.deepEqual(norm(result.index_native_rise_brackets),rise);
assert.deepEqual(norm(result.index_native_fall_brackets),fall);
assert.deepEqual(result.index_native_left_censored_after_gap,censored);
const mainNative=native.filter(([t])=>include(t)), maxNative=Math.max(...mainNative.map(([,v])=>v));
assert.equal(result.index_native.approved_samples,mainNative.length);
assert.equal(result.index_native.at_or_above,mainNative.filter(([,v])=>v>=28000000).length);
assert.equal(units(result.index_native.peak_ft),maxNative);
assert.deepEqual(result.index_native.peak_times,mainNative.filter(([,v])=>v===maxNative).map(([t])=>iso(t)));
assert.equal(result.warning_skill_estimated,false);
assert.equal(result.original_stage_datum_confirmed_by_this_audit,false);
console.log(JSON.stringify({exact_pairs:lines.length,native_samples:admitted.size,raw_rows:raw,
  exact_boundary_duplicates:duplicates,grid_runs:runs.length,gap_runs:intervals.length,native_rises:rise.length,native_falls:fall.length,
  independent_audit:"grid and all native summaries, crossing brackets, qualification and gap intervals matched"},null,2));

