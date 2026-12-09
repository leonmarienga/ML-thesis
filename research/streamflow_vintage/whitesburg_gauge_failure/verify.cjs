const fs = require('node:fs');
const assert = require('node:assert/strict');
const out = JSON.parse(fs.readFileSync('results.json', 'utf8'));
const elapsed = (Date.UTC(2022, 6, 29, 13, 35, 12) - Date.UTC(2022, 6, 28, 14, 29, 24))/1000;
assert.equal(out.document_timestamp_separation_s, elapsed);
assert.equal(elapsed, 83148);
assert.deepEqual(out.matrix.map(x => x.all_cited_clocks_before_cutoff),
  [['N2', 'N3'], ['U1', 'N2', 'N3'], ['U1', 'U2', 'K1', 'N2', 'N3']]);
assert.deepEqual(out.matrix.map(x => x.document_timestamps_before_cutoff),
  [[], ['U1'], ['U1', 'U2']]);
assert.ok(out.matrix.every(x => x.verified_recipient_clock.length === 0));
assert.equal(out.conditional_documentary_lower_bound_ft, String((147 + 60)/10));
assert.equal(out.thresholds_with_no_upper_bound['21.5'], 'unresolved');
assert.ok(out.later_report_central_value_above_teaching_threshold);
console.log('Independent UTC arithmetic and hand-enumerated comparison passed.');
