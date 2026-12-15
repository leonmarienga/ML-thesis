const {ma,finance}=require('./source.json'), y=require('./result.json');
const assert=require('node:assert/strict');
assert.equal(y.arithmetic_fos_plus_dfa_federal_usd_not_signed_net, ma.reported_total[2]-ma.dfa_state_usd);
assert.equal(y.report_total_minus_available_ma_usd, ma.reported_total[2]-finance.available_obligations_total_usd+finance.available_grants_temporary_housing_usd+finance.available_all_other_usd);
assert.equal(y.ma_scope_reported_total_not_active, (ma.fos[0]-ma.fos[1])+(ma.dfa[0]-ma.dfa[1]));
console.log('Three independently rearranged identities pass.');
