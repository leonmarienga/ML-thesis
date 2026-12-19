import {readFileSync} from 'node:fs';
function build(pred,metric){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const rows=s=>{const [head,...lines]=s.trim().split(/\r?\n/).map(x=>x.split(','));return lines.map(row=>{assert(row.length===head.length,"CSV width");return Object.fromEntries(head.map((x,i)=>[x,row[i]]));});};
 const defs={
 fixed_metadata_purged_forward:["Declaration metadata", "forward_holdout", "metadata_only"],
 fixed_metadata_purged_LFYO_descriptive:["Leave-one-fiscal-year-out metadata","descriptive_nonchronological","metadata_only"],
 fixed_metadata_lag36_proxy:["Lagged metadata proxy","forward_holdout","proxy_not_authenticated"],
 metadata_without_program_flags:["Metadata without program flags","forward_holdout","metadata_only"],
 T0_action_proxy:["Original action dates by declaration","forward_holdout","proxy_not_authenticated"],
 T72_action_proxy:["Original action dates through +72h","forward_holdout","proxy_not_authenticated"],
 T72_action_and_recent_advisory_proxy:["Action date and recent advisory proxies through +72h","forward_holdout","proxy_not_authenticated"],
 final_mission_counts_retrospective_only:["Final mission counts","retrospective","later_information"]
 };
 const records=rows(pred),ledger=rows(metric), variants=Object.keys(defs);
 const gate=r=>assert(/^(2019|202[0-4])$/.test(r.fyDeclared)&&Object.hasOwn(defs,r.variant),"disallowed fiscal year or variant");
 records.forEach(gate); assert(records.length===3008,"row count");
 const integers=(v)=>/^\d+$/.test(v), sum=x=>x.reduce((a,b)=>a+b,0), close=(a,b,t=1e-10)=>assert(Math.abs(a-b)<=t,`${a} != ${b}`);
 const bands=[0,100000,1000000,50000000,200000000,500000000];
 let shared;
 const out=variants.map(id=>{
 const values=records.filter(r=>r.variant===id), matrix=Array.from({length:6},()=>Array(6).fill(0));
 const ids=new Map(), targets=[],errors=[];assert(values.length===376,"variant count");
 values.forEach(r=>{
  assert(integers(r.disasterNumber)&&integers(r.actual_band)&&r.target!==""&&r.amount_usd!=="","missing keys or numbers");
  const target=+r.target,predicted=+r.amount_usd,band=+r.actual_band;
  const probs=bands.map((_,i)=>r["p_"+i]).map(s=>{assert(s!=="","missing probability");return +s;});
  assert(Number.isFinite(target)&&target>=0&&Number.isFinite(predicted)&&predicted>=0&&probs.every(p=>Number.isFinite(p)&&p>=0&&p<=1),"nonfinite amount or probability");
  close(sum(probs),1,1e-8);assert(band===bands.filter(b=>target>=b).length-1,"band mismatch");
  assert(!ids.has(r.disasterNumber),"duplicate declaration");ids.set(r.disasterNumber,[r.fyDeclared,r.event_group,r.target,r.actual_band].join('|'));
  const p=probs.indexOf(Math.max(...probs));matrix[band][p]++;targets.push(target);errors.push(Math.abs(target-predicted));
 });
 if(shared) assert([...ids].every(([k,v])=>shared.get(k)===v),"roster mismatch"); else shared=ids;
 const cols=bands.map((_,i)=>sum(matrix.map(x=>x[i]))), bandStats=bands.map((_,i)=>{const tp=matrix[i][i],support=sum(matrix[i]),positives=cols[i];return {support,predicted:positives,true_positive:tp,recall:tp/support,precision:positives?tp/positives:null,f1:(support+positives)?2*tp/(support+positives):null};});
 const mean=sum(targets)/376;
 const stats={accuracy:sum(bandStats.map(x=>x.true_positive))/376,macro_precision:sum(bandStats.map(x=>x.precision??0))/6,macro_f1:sum(bandStats.map(x=>x.f1??0))/6,mae_usd:sum(errors)/376,r2:1-sum(errors.map(e=>e*e))/sum(targets.map(t=>(t-mean)**2))};
 const l=ledger.find(x=>x.variant===id&&x.scope==="same_forward_376");assert(l,"missing metric source");Object.entries(stats).forEach(([k,v])=>close(v,+l[k],k==="mae_usd"?0.00001:1e-10));
 const tailActual=sum(bandStats.slice(3).map(x=>x.support)),tailPred=sum(cols.slice(3)),tailHit=sum(matrix.slice(3).map(row=>sum(row.slice(3))));
 return {id,label:defs[id][0],split:defs[id][1],information:defs[id][2],n:376,matrix,bands:bandStats,metrics:stats,alert_50m:{actual:tailActual,alerts:tailPred,hits:tailHit}};
 });
 const archived=ledger.find(x=>x.variant==="archived_track_A_descriptive"&&x.scope==="all_historical_912");
 assert(Math.round(+archived.accuracy*912)===830,"frozen anchor");
 return {version:1,band_lower_usd:bands,source_ref:"b0b6edb229d112dd6d11896a512bf1112414e4f6",matched_376:out,separate_historical_reference:{n:912,routing_hits:830,split:"retrospective_outcome_conditioned",matrix:null,metrics:Object.fromEntries(["accuracy","macro_precision","macro_f1","mae_usd","r2"].map(k=>[k,+archived[k]]))}};
}
if(process.argv.length!==4)throw Error('Usage: node build.mjs predictions.csv metrics.csv');
console.log(JSON.stringify(build(readFileSync(process.argv[2],'utf8'),readFileSync(process.argv[3],'utf8')),null,2));
