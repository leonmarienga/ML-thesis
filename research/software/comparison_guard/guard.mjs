import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';

const base = 'https://github.com/leonmarienga/ML-thesis/blob/4227e083123ce093f217c33c0852f8038cb72392/';
const prefix = 'research/software/openfema_evaluation_seed/';
const source = (path, blob, local) => Object.freeze({path, blob, url:base+path, local});
export const sources = Object.freeze({
  timing: source(prefix+'evaluation.json','b739f0bd351222a5e0ae339e6abc519815e9d4ed','../openfema_evaluation_seed/evaluation.json'),
  bands: source(prefix+'band_count_panel.json','eef0422aa43a3ac91f76964992356a26cd6d0efa','../openfema_evaluation_seed/band_count_panel.json'),
  quota: source('research/funding_rl/timing_equal_review_budget/result.json','1d598d18fd350004b55a7210b96b70c761c935ba','../../funding_rl/timing_equal_review_budget/result.json')
});

const timingInfo = Object.freeze({
  fixed_metadata_purged_forward:['declaration','metadata','timing-study'],
  fixed_metadata_purged_LFYO_descriptive:['declaration','metadata','nonchronological'],
  fixed_metadata_lag36_proxy:['lag36-proxy','lagged metadata proxy','timing-study'],
  metadata_without_program_flags:['declaration','metadata','timing-study'],
  T0_action_proxy:['declaration','action-date proxy','timing-study'],
  T72_action_proxy:['plus72','action-date proxy','timing-study'],
  T72_action_and_recent_advisory_proxy:['plus72','action-date and advisory proxies','timing-study'],
  final_mission_counts_retrospective_only:['final','later mission counts','retrospective']
});
const quotaArms = new Set(['fixed_metadata_purged_forward','T0_action_proxy','T72_action_proxy']);
const timingArms = quotaArms;
const studyCaveat = 'Previously examined FY2019–24 cohort; descriptive archive evidence, not independent confirmation or live performance.';
const metadataMetrics = {
  accuracy:'exact six-band accuracy',
  macro_precision:'six-band macro precision (source convention)',
  macro_f1:'six-band macro F1 (source convention)',
  mae_usd:'mean absolute error (USD, all declarations)',
  r2:'coefficient of determination (USD predictions)',
  tail_mae_usd:'mean absolute error (USD, actual obligations ≥ USD 50M)',
  alert50_recall:'binary recall of actual obligations ≥ USD 50M',
  alert50_precision:'binary precision of actual obligations ≥ USD 50M'
};
const bandMetrics = ['recall','precision','f1'];
function metricMeta(key) {
  const match = /^band([1-6])_(recall|precision|f1)$/.exec(key);
  if (match) return {label:'six-band '+match[2]+' · band '+match[1], direction:'higher'};
  if (Object.hasOwn(metadataMetrics,key)) return {label:metadataMetrics[key],direction:key.endsWith('mae_usd')?'lower':'higher'};
  return null;
}
const isAlert = metric => metric.startsWith('alert50_');
const ratio = (num,den) => den>0 ? num/den : null;
const reading = (value, numerator=null, denominator=null) => ({value,numerator,denominator});
const deepFreeze = v => {
  if (v!==null && typeof v==='object' && !Object.isFrozen(v)) {
    for (const x of Object.values(v)) deepFreeze(x);
    Object.freeze(v);
  }
  return v;
};
function checkedInput(bytes, src) {
  if (typeof bytes==='string') bytes=Buffer.from(bytes);
  const actual=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
  if (actual!==src.blob) throw Error('Unrecognized evidence bytes: '+src.path);
  return JSON.parse(bytes.toString('utf8'));
}
const reject = code => Object.freeze({status:'separate',code,ranked:false,items:[]});
const alert = (hits,actual,alerts,policy) => ({
  workload:{alerts,actual,policy},
  values:{alert50_recall:reading(ratio(hits,actual),hits,actual),alert50_precision:reading(ratio(hits,alerts),hits,alerts)}
});

// No row objects or user metrics are accepted by comparison. The only
// ranked rows come from exact repository blobs verified during construction.
export function makeGuard(inputs) {
  const timing=checkedInput(inputs.timing,sources.timing);
  const bands=checkedInput(inputs.bands,sources.bands);
  const quota=checkedInput(inputs.quota,sources.quota);
  const registry=new Map();
  const put=row => {if (registry.has(row.id)) throw Error('duplicate id'); registry.set(row.id,deepFreeze(row));};
  for (const x of timing.matched_376) {
    const [clock,availability,evidence]=timingInfo[x.id];
    const sc=alert(x.alert_50m.hits,x.alert_50m.actual,x.alert_50m.alerts,'argmax-class-in-upper-three');
    const ms=Object.fromEntries(Object.entries(x.metrics).map(([k,v])=>[k,reading(v)]));
    ms.accuracy=reading(x.metrics.accuracy,x.bands.reduce((n,b)=>n+b.true_positive,0),x.n);
    x.bands.forEach((b,i)=>bandMetrics.forEach(k=>{
      const den={recall:b.support,precision:b.predicted,f1:b.support+b.predicted}[k];
      const num=(k==='f1'?2:1)*b.true_positive;
      ms['band'+(i+1)+'_'+k]=reading(b[k],num,den);
    }));
    put({id:'timing:'+x.id,arm:x.id,label:x.label,study:'timing',cohort:'timing-seed-376',size:x.n,
      split:x.split,evidence,clock,availability,workload:sc.workload,values:{...ms,...sc.values},source:sources.timing,
      caveat:studyCaveat+' Action dates are not receipt times.'});
  }
  for (const [i,x] of bands.rows.entries()) {
    const c=x.alerts_at_predicted_50m;
    const sc=alert(c.true_positive,c.true_positive+c.false_negative,c.true_positive+c.false_positive,'predicted-usd-at-least-50m');
    put({id:'band-count:'+(i+1),arm:x.arm,label:x.arm,study:'band-count',cohort:'band-count-376',size:bands.cohort.held_declarations,
      split:'forward_holdout',evidence:'matched-band-count',clock:'common-benchmark',availability:'shared experiment recipe',
      workload:sc.workload,values:{mae_usd:reading(x.pooled_mae_usd_at_source_precision),tail_mae_usd:reading(x.tail_mae_usd_at_source_precision),...sc.values},
      monetaryPrecisionUsd:1000,source:sources.bands,caveat:studyCaveat+' This fixed-six sensitivity arm is not Track A.'});
  }
  for (const x of quota.arms) {
    if(!quotaArms.has(x.arm) || x.quota!==40) throw Error('quota mismatch');
    const t=registry.get('timing:'+x.arm);
    const sc=alert(x.hits,quota.positives,x.quota,'annual-ceiling-10pct-sum-probabilities');
    put({id:'quota:'+x.arm,arm:x.arm,label:t.label,study:'quota',cohort:'timing-seed-376',size:quota.n,
      split:t.split,evidence:'timing-study',clock:t.clock,availability:t.availability,workload:sc.workload,
      values:sc.values,source:sources.quota,caveat:studyCaveat+' Equal quota is a retrospective annual batch, not an online queue.'});
  }
  const historical=timing.separate_historical_reference;
  put({id:'historical:track-a',label:'Frozen Track A historical reference',study:'historical',cohort:'frozen-912',size:historical.n,
    split:historical.split,clock:'retrospective outcome-conditioned',evidence:'outcome-conditioned',
    values:{accuracy:reading(historical.metrics.accuracy,historical.routing_hits,historical.n)},
    source:sources.timing,workload:null,caveat:'830 of 912. Outcome-conditioned historical diagnostic, not prospective accuracy. No comparable matrix.'});

  // options.mode is explicit: matched rank, descriptive timing contrast,
  // or display-only points on the same historical workload trade-off.
  function compare(selected, metric, mode='rank') {
    if (!Array.isArray(selected)||selected.length<2||new Set(selected).size!==selected.length) return reject('invalid-selection');
    if (!['rank','timing','workload-tradeoff'].includes(mode)) return reject('invalid-mode');
    const info=typeof metric==='string'?metricMeta(metric):null;
    if (!info) return reject('unknown-metric');
    if (selected.some(x=>typeof x!=='string'||!registry.has(x))) return reject('imported-or-unregistered');
    const rows=selected.map(x=>registry.get(x));
    if (rows.some(x=>x.split!=='forward_holdout')) return reject('outcome-conditioned-or-descriptive-control');
    const first=rows[0];
    if (rows.some(x=>x.study!==first.study||x.cohort!==first.cohort||x.size!==first.size)) return reject('different-study-or-cohort');
    if (rows.some(x=>!Object.hasOwn(x.values,metric)||!Number.isFinite(x.values[metric].value))) return reject('metric-unavailable');
    const workloads=rows.map(x=>x.workload);
    const sameClock=rows.every(x=>x.clock===first.clock&&x.availability===first.availability);
    if (mode==='timing') {
      if (!['timing','quota'].includes(first.study)||rows.some(x=>!timingArms.has(x.arm))||
          sameClock||(first.study==='timing'&&isAlert(metric))) return reject('not-a-matched-timing-contrast');
    }
    if (mode==='workload-tradeoff'&&(!isAlert(metric)||!['band-count','timing'].includes(first.study)||
        (first.study==='timing'&&rows.some(x=>!timingArms.has(x.arm))))) return reject('not-a-workload-tradeoff');
    if (mode==='rank') {
      if (!sameClock) return reject('different-information-clock');
      if (isAlert(metric)) {
        if (first.study!=='quota') return reject('not-a-fixed-review-budget');
        if (!workloads.every(w=>w.policy===workloads[0].policy&&w.alerts===workloads[0].alerts&&w.actual===workloads[0].actual)) return reject('different-review-workloads');
      }
    }
    const items=rows.map(x=>({id:x.id,label:x.label,clock:x.clock,availability:x.availability,
      ...x.values[metric],workload:isAlert(metric)?x.workload:null,monetaryPrecisionUsd:x.monetaryPrecisionUsd??null,source:x.source,caveat:x.caveat}));
    if(mode==='rank') items.sort((a,b)=>info.direction==='lower'?a.value-b.value:b.value-a.value);
    return deepFreeze({status:mode==='rank'?'matched-historical-ranking':'descriptive-only',mode,ranked:mode==='rank',metric,definition:info,...(mode==='workload-tradeoff'?{warning:'Different realized workloads can change screening performance. Do not rank these as equal-budget evidence.'}:{}),items});
  }
  return Object.freeze({rows:deepFreeze([...registry.values()]),historicalReference:deepFreeze(historical),compare});
}
export function loadGuard() {
  return makeGuard(Object.fromEntries(Object.entries(sources).map(([k,src])=>[k,readFileSync(new URL(src.local,import.meta.url))])));
}
if (process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const [mode,metric,...selected]=process.argv.slice(2);
  const g=loadGuard();
  console.log(JSON.stringify(mode===undefined?{rows:g.rows,historicalReference:g.historicalReference}:g.compare(selected,metric,mode),null,2));
}
