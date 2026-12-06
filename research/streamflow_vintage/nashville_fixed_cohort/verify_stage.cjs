"use strict";
// Independent stream-level audit of source rows, missingness and the peak.
const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto"), assert=require("node:assert/strict");
const root=process.argv[2], status=JSON.parse(fs.readFileSync(process.argv[3]));
const step=30*60*1000, from=Date.parse("2022-01-01T00:00:00Z"), to=Date.parse("2022-04-01T00:00:00Z");
let raw=0, dups=0, blocks=0;const obs=new Map();
for(const partition of status.partitions) {
 if(partition.status!=="preserved") continue;
 const data=fs.readFileSync(path.join(root,partition.name+".json"));
 assert.equal(crypto.createHash("sha256").update(data).digest("hex"),partition.sha256);
 blocks++;
 const j=JSON.parse(data);
 for(const {properties:p} of j.features) {
  raw++;
  assert.equal(p.monitoring_location_id,"USGS-03431500");
  assert.equal(p.time_series_id,"050690da40c2403caba67006be8e4d6e");
  assert.equal(p.parameter_code,"00065");
  assert.equal(p.statistic_id,"00011");
  assert.equal(p.unit_of_measure,"ft");
  const millis=Date.parse(p.time);
  if(obs.has(millis)) {assert.deepEqual(p,obs.get(millis));dups++}
  obs.set(millis,p);
 }
}
const metrics={raw,dups,blocks,paddedMissing:0,indexMissing:0,indexApproved:0,indexFlagged:0,
  indexCrossingSamples:0,paddedRuns:0,indexPeak:null,peakTimes:[]};
let lastAbove=false;
for(let t=from-96*step;t<=to+96*step;t+=step) {
 const p=obs.get(t), index=t>=from&&t<to;
 if(!p) {metrics.paddedMissing++;if(index)metrics.indexMissing++}
 const ok=p&&p.approval_status==="Approved"&&p.qualifier===null;
 const value=ok?Number(p.value):null;
 if(value!==null&&value>=40&&!lastAbove)metrics.paddedRuns++;
 lastAbove=value!==null&&value>=40;
 if(!index)continue;
 if(!ok){if(p)metrics.indexFlagged++;continue}
 metrics.indexApproved++;
 if(value>=40)metrics.indexCrossingSamples++;
 if(metrics.indexPeak===null||value>metrics.indexPeak) {metrics.indexPeak=value;metrics.peakTimes=[]}
 if(value===metrics.indexPeak)metrics.peakTimes.push(new Date(t).toISOString().replace(".000Z","+00:00"));
}
const primary=JSON.parse(fs.readFileSync(process.argv[4]));
const k=primary.coverage;
assert.deepEqual([metrics.raw,metrics.dups,metrics.blocks,metrics.paddedMissing,metrics.indexMissing,metrics.indexApproved,metrics.indexFlagged,metrics.indexCrossingSamples,metrics.paddedRuns],
 [k.raw_rows,k.exact_boundary_duplicates||0,k.certified_partitions,k.padded_missing||0,k.index_missing||0,k.index_approved_exact||0,k.index_qualified_or_unapproved||0,primary.index_at_or_above_samples,primary.padded_raw_runs_at_or_above]);
assert.equal(metrics.indexPeak,primary.index_peak_ft===null?null:Number(primary.index_peak_ft));
assert.deepEqual(metrics.peakTimes,primary.index_peak_times);
console.log(JSON.stringify(metrics));
