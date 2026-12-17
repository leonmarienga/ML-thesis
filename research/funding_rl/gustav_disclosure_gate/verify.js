const assert=require('node:assert/strict');
const saved=require('./results.json');
const expected=[
[1200000,0,[3,4,5,6]], [1200000,200000,[3,4,5,6]], [1200000,1200000,[1,3,4,5,6]],
[49000000,0,[3,4,5,6]], [49000000,200000,[3,4,5,6]], [49000000,49000000,[1,3,4,5,6]],
[199000000,0,[4,5,6]], [199000000,200000,[4,5,6]], [199000000,199000000,[1,3,4,5,6]],
[499000000,0,[5,6]], [499000000,200000,[5,6]], [499000000,499000000,[1,3,4,5,6]]];
assert.deepEqual(saved.cases,expected);
assert.equal(saved.fixture_ledgers,6012);
const day=j=>Date.parse(j)/864e5;
assert.deepEqual(saved.nominal_effective_to_register_days,
 {LA_EM_3289:day('2008-09-17')-day('2008-08-29'),AL_EM_3292:day('2008-09-17')-day('2008-08-30'),LA_DR_1786:day('2008-09-17')-day('2008-09-02')});
assert.equal(saved.witnesses.cancellation_breaks_issue_sum_lower_bound.reduce((a,b)=>a-b),1200000);
assert.deepEqual(saved.witnesses.one_hidden_item_changes_band_at, [49,199,499].map(n=>(n+1)*1e6));
console.log('12 exact band sets and 3 printed-date differences independently checked.');
