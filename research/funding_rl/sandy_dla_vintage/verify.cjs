const assert=require('node:assert/strict');
const x=require('./results.json');
assert.deepEqual(Object.values(x),[22,21,9,13,21,-10000000,6370809,true,false,0]);
const eligible=Array.from({length:30},(_,i)=>i+1).filter(x=>x>=2&&x<23);
assert.equal(eligible.length,x.misdated_replacement_if_performance_used_as_action_days);
assert.equal(1811840+4558969,x.questioned_cost_sum_usd_not_ledger_transaction);
console.log('Independent calendar enumeration and arithmetic passed.');
