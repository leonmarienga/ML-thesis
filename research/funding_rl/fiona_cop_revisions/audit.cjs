const assert=require('node:assert/strict'), {editions,declaration_date}=require('./source.json'),r=require('./result.json');
const dates=editions.map(e=>Math.floor(Date.parse(e.snapshot)/86400000)-Math.floor(Date.parse(declaration_date)/86400000));
assert.deepEqual(r.elapsed_days,dates);
const gaps=editions.map(e=>e.rows.reduce((s,row)=>s-row[5],e.summary.obligated));
assert.equal(gaps[1]-gaps[0],r.unreconciled_summary_change_usd);
assert.equal(r.displayed_open_sum_difference_usd,r.obligation_difference_usd-(gaps[1]-gaps[0]));
assert.ok(editions[0].summary.obligated>=50e6&&editions[0].summary.obligated<200e6&&editions[1].summary.obligated>=500e6);
console.log("Independent dates, open/summary partition differences, and band boundaries agree.");
