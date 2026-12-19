import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { loadGuard, makeGuard, sources } from './guard.mjs';

const g=loadGuard();
const meta='timing:fixed_metadata_purged_forward';
const noFlags='timing:metadata_without_program_flags';
const t0='timing:T0_action_proxy';
const t72='timing:T72_action_proxy';
const historical='historical:track-a';
const quota=['quota:fixed_metadata_purged_forward','quota:T0_action_proxy','quota:T72_action_proxy'];
const result=(ids,key,mode)=>g.compare(ids,key,mode);
const expectSeparate=(ids,key,mode,code)=>{
  const v=result(ids,key,mode);
  assert.equal(v.status,'separate'); assert.equal(v.code,code);
  assert.equal(v.ranked,false); assert.deepEqual(v.items,[]);
};

test('registry restores source provenance and preserves historical object',()=>{
  const seed=JSON.parse(readFileSync(new URL(sources.timing.local,import.meta.url),'utf8'));
  assert.equal(g.rows.length,20);
  assert.deepEqual(g.historicalReference,seed.separate_historical_reference);
  assert.equal(g.historicalReference.routing_hits,830);
  assert.equal(g.historicalReference.n,912);
  assert.equal(g.historicalReference.matrix,null);
  assert.ok(g.rows.every(r=>r.source.url.includes('/4227e083')));
  assert.throws(()=>{g.rows[0].values.accuracy.value=1;}, TypeError);
});
test('pins all three inputs and refuses modified aggregate bytes',()=>{
  const copies=Object.fromEntries(Object.entries(sources).map(([k,s])=>[k,readFileSync(new URL(s.local,import.meta.url))]));
  assert.equal(makeGuard(copies).rows.length,20);
  for(const k of Object.keys(copies)){
    const altered={...copies,[k]:Buffer.concat([copies[k],Buffer.from(' ')] )};
    assert.throws(()=>makeGuard(altered),/Unrecognized evidence bytes/);
  }
});
test('matched dollar comparisons preserve precision and scope',()=>{
  const v=result(['band-count:3','band-count:8'],'mae_usd');
  assert.equal(v.status,'matched-historical-ranking'); assert.equal(v.ranked,true);
  assert.deepEqual(v.items.map(x=>[x.value,x.monetaryPrecisionUsd]),[[19508000,1000],[88095000,1000]]);
  assert.notEqual(v.items[1].id,historical);
  assert.equal(result(['band-count:3','band-count:8'],'tail_mae_usd').definition.label.includes('actual obligations'),true);
  expectSeparate(['band-count:3','band-count:8'],'r2',undefined,'metric-unavailable');
  expectSeparate([meta,'band-count:3'],'mae_usd',undefined,'different-study-or-cohort');
});
test('timing output allows specific descriptive contrasts only',()=>{
  const v=result([t72,meta,t0],'accuracy','timing');
  assert.equal(v.status,'descriptive-only'); assert.equal(v.ranked,false);
  assert.deepEqual(v.items.map(x=>[x.numerator,x.denominator]),[[241,376],[173,376],[182,376]]);
  expectSeparate([t0,t72],'accuracy',undefined,'different-information-clock');
  expectSeparate(['timing:fixed_metadata_lag36_proxy',t72],'accuracy','timing','not-a-matched-timing-contrast');
  expectSeparate([meta,t72],'alert50_recall','timing','not-a-matched-timing-contrast');
  const matched=result([meta,noFlags],'accuracy');
  assert.equal(matched.ranked,true);
});
test('alert denominator, actual review counts and review policy remain distinct',()=>{
  const raw=result([meta,t0,t72],'alert50_recall','workload-tradeoff');
  assert.equal(raw.ranked,false);
  assert.deepEqual(raw.items.map(x=>[x.numerator,x.denominator,x.workload.alerts]),[[10,13,45],[10,13,44],[9,13,23]]);
  assert.equal(raw.items[0].workload.policy,'argmax-class-in-upper-three');
  const fixed=result(quota,'alert50_recall','timing');
  assert.deepEqual(fixed.items.map(x=>[x.numerator,x.denominator,x.workload.alerts]),[[11,13,40],[11,13,40],[13,13,40]]);
  assert.equal(fixed.ranked,false);
  assert.equal(fixed.items[0].workload.policy,'annual-ceiling-10pct-sum-probabilities');
  expectSeparate([meta,quota[0]],'alert50_recall','workload-tradeoff','different-study-or-cohort');
  expectSeparate(['band-count:3','band-count:8'],'alert50_recall',undefined,'not-a-fixed-review-budget');
  expectSeparate(['band-count:6','band-count:8'],'alert50_precision','workload-tradeoff','metric-unavailable');
  const cost=result(['band-count:3','band-count:8'],'alert50_precision','workload-tradeoff');
  assert.deepEqual(cost.items.map(x=>[x.numerator,x.denominator,x.workload.policy]),[[10,45,'predicted-usd-at-least-50m'],[3,5,'predicted-usd-at-least-50m']]);
  const b=result([meta,t72],'band6_recall','timing');
  assert.equal(b.definition.label,'six-band recall · band 6');
  assert.deepEqual(b.items.map(x=>x.denominator),[3,3]);
});
test('outcome-conditioned, retrospective, nonchronological, oracle and imported inputs are never ranked',()=>{
  for (const row of [historical,'timing:fixed_metadata_purged_LFYO_descriptive','timing:final_mission_counts_retrospective_only'])
    for (const mode of ['rank','timing','workload-tradeoff'])
      expectSeparate([meta,row],'accuracy',mode,'outcome-conditioned-or-descriptive-control');
  for (const row of [{id:meta,verified:true},'oracle-perfect-routing','__proto__','uploaded:run-1'])
    expectSeparate([meta,row],'accuracy',undefined,'imported-or-unregistered');
  expectSeparate([meta,meta],'accuracy',undefined,'invalid-selection');
  expectSeparate([meta,t72],'toString',undefined,'unknown-metric');
});
test('standalone CLI uses the same fail-closed entry point',()=>{
  const path=fileURLToPath(new URL('./guard.mjs',import.meta.url));
  const run=(...args)=>{
    const p=spawnSync(process.execPath,[path,...args],{encoding:'utf8',cwd:'/tmp'});
    assert.equal(p.status,0,p.stderr); return JSON.parse(p.stdout);
  };
  assert.equal(run('rank','mae_usd','band-count:3','band-count:8').items[0].id,'band-count:8');
  assert.equal(run('rank','accuracy',meta,historical).code,'outcome-conditioned-or-descriptive-control');
});
