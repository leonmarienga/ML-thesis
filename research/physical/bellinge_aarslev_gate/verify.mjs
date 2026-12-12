import fs from 'node:fs';
import assert from 'node:assert/strict';

const [expected, masks] = process.argv.slice(2).map(f => JSON.parse(fs.readFileSync(f, 'utf8')));
let n = 0;
for (const [year, {n: size, lev, valid, wet}] of Object.entries(masks)) {
  const mark = (indices, len) => {
    const bits = new Int8Array(len);
    indices.forEach(i => { assert(Number.isInteger(i) && i >= 0 && i < len && !bits[i]); bits[i] = 1; });
    return bits;
  };
  const level = mark(lev, size*10), rain = mark(valid, size), pos = mark(wet, size);
  let anchors = 0, intersection = 0;
  const conditioned = new Int8Array(size);
  const totals = [0,0,0], wetTotals = [0,0,0];
  let dryOrWetRun = 0;
  for (let k = 0; k < size; k++) {
    assert(pos[k] <= rain[k]);
    dryOrWetRun = rain[k] ? dryOrWetRun+1 : 0;
    conditioned[k] = dryOrWetRun < 3 ? 0 : 1 + Math.max(pos[k],pos[k-1],pos[k-2]);
  }
  for (let k = 5; k < size-1; k++) {
    if (!level[10*k] || !level[10*k+10]) continue;
    anchors++;
    const q = conditioned[k] * conditioned[k-1] * conditioned[k-2];
    if (q > 0) intersection++;
    for (let d=0; d<3; d++) {
      totals[d] += Number(conditioned[k-d] > 0);
      wetTotals[d] += Number(conditioned[k-d] === 2);
    }
  }
  const a=expected.years[year];
  assert.equal(a.level_anchors, anchors);
  assert.equal(a.complete_all_lags, intersection);
  assert.equal(a.counts.positive, wet.length);
  assert.equal(a.counts.zero, valid.length - wet.length);
  for (let d=0; d<3; d++) {
    assert.deepEqual(a.lags[d*10],{complete: totals[d], wet: wetTotals[d]});
    n += 2;
  }
  n += 4;
}
console.log('Independent JavaScript window arithmetic:', n, 'aggregate counts matched.');
