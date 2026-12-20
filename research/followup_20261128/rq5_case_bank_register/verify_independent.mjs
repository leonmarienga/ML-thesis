import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

const raw = readFileSync(process.argv[2] || 'fictional_register.json');
const rows = JSON.parse(raw);
const receipt = JSON.parse(readFileSync('verified_receipt.json'));
const cases = rows.scenarios.filter(x => x.split === 'rehearsal');
const calibrate = rows.scenarios.filter(x => x.split === 'calibration');
assert.equal(cases.length, 4);
assert.equal(new Set(cases.map(x => x.family_id)).size, 4);
assert(cases.every(x => !calibrate.some(y => y.family_id === x.family_id)));
const ids = cases.map(x => x.case_id);
const freq = (slots, caseId, position) =>
  slots.filter(x => x.ordered_case_ids[position] === caseId).length;
const preceded = (slots, p, t) =>
  slots.flatMap(x => x.ordered_case_ids.slice(1).map((y, i) => [x.ordered_case_ids[i], y]))
    .filter(([a,b]) => a === p && b === t).length;
const sortedSequences = slots => slots.map(x => JSON.stringify(x.ordered_case_ids)).sort();
const no = rows.scripted_slots.filter(x => x.arm === 'scripted_unaided');
const advice = rows.scripted_slots.filter(x => x.arm === 'scripted_hybrid');
assert.deepEqual(sortedSequences(no), sortedSequences(advice));
assert.equal(new Set(rows.scripted_slots.map(x => x.slot_id)).size, 8);
for (const arm of [no, advice]) {
  assert.equal(arm.length, 4);
  for (const c of ids) {
    for (let i = 0; i < ids.length; i++) assert.equal(freq(arm, c, i), 1);
    for (const other of ids) assert.equal(preceded(arm, other, c), Number(other !== c));
  }
}
const cyclic = ids.map((_,i) => ({ordered_case_ids:[...ids.slice(i),...ids.slice(0,i)]}));
assert(ids.every(c => ids.every((_,i) => freq(cyclic, c, i) === 1)));
assert.equal(ids.flatMap(a => ids.filter(b => b !== a && preceded(cyclic,a,b))).length, 4);
assert.deepEqual(rows.ai_replays.map(x=>x.case_id).sort(), ids.slice().sort());
assert.equal(new Set(rows.ai_replays.map(x=>x.controller_id)).size, 1);
assert.equal(receipt.register_sha256, createHash('sha256').update(raw).digest('hex'));
assert.equal(receipt.scores_generated, false);
console.log('Independent check: 32 position cells and 24 distinct predecessor cells across two arms; a cyclic order fills 16 position cells but only 4 of 12 distinct predecessor cells per arm. Four AI manifest slots, no outcomes.');

// Exhaust all four-element subsets of the permutations, treating slot labels as irrelevant.
const permutations = xs => xs.length
  ? xs.flatMap((x,i) => permutations(xs.filter((_,j) => j !== i)).map(p => [x,...p])) : [[]];
const all = permutations(ids);
let total = 0, positionBalanced = 0, bothBalanced = 0;
for (let a=0; a<24; a++) for (let b=a+1; b<24; b++)
  for (let c=b+1; c<24; c++) for (let d=c+1; d<24; d++) {
    const set = [a,b,c,d].map(i => ({ordered_case_ids:all[i]}));
    total++;
    if (!ids.every(x => ids.every((_,i) => freq(set,x,i) === 1))) continue;
    positionBalanced++;
    if (ids.every(x => ids.every(y => preceded(set,y,x) === Number(x!==y)))) bothBalanced++;
  }
assert.deepEqual([total, positionBalanced, bothBalanced], [10626,24,6]);
console.log('Unlabelled four-sequence schedules: 10,626 possible, 24 position-balanced, six also predecessor-balanced.');
