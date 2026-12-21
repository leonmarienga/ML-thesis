// Fictional mutation test; no historical or protected input.
import assert from 'node:assert/strict';
// Multiple fictional clocks, not implementations of the historical rules.
const rules = {fixture_a:0,fixture_b:24,fixture_c:72,fixture_d:168};
const traces = [];
function simulate(row, mode, cache) {
  const cacheKey = row.name;
  const materialized = cache?.get(cacheKey) ?? {
    admissible: row.issued <= row.cutoff ? row.observed : 0,
    late: row.amended,
  };
  cache?.set(cacheKey, materialized);
  const eligible = mode === 'direct' ? row.funding < 50 :
    mode === 'descendant' ? materialized.late : materialized.admissible;
  return [Boolean(eligible), eligible ? 1 : 0];
}
for (const [name,cutoff] of Object.entries(rules)) {
  const first = {name, cutoff, issued: cutoff - 1, observed: 1, amended: 1, funding: 20};
  const labelOnly = {...first, funding: 90};
  const upstream = {...labelOnly, amended: 0};
  const accepted = {...first, observed: 0};
  const equal = (x,y) => JSON.stringify(x) === JSON.stringify(y);
  const frozenLateCache = new Map();
  simulate(first, 'descendant', frozenLateCache);
  const direct = equal(simulate(first,'direct'),simulate(labelOnly,'direct'));
  const descendantLabel = equal(simulate(first,'descendant'),simulate(labelOnly,'descendant'));
  const descendantCold = equal(simulate(first,'descendant'),simulate(upstream,'descendant'));
  const descendantWarm = equal(simulate(first,'descendant',frozenLateCache),simulate(upstream,'descendant',frozenLateCache));
  const strictCold = equal(simulate(first,'strict'),simulate(upstream,'strict'));
  const strictPositive = !equal(simulate(first,'strict'),simulate(accepted,'strict'));
  const gate = {name,direct,descendantLabel,descendantCold,descendantWarm,strictCold,strictPositive};
  assert.deepEqual(Object.values(gate).slice(1),[false,true,false,true,true,true]);
  traces.push(gate);
}
console.log(JSON.stringify(traces,null,2));
