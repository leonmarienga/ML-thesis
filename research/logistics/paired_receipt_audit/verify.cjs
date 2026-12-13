// Independently score bit masks with closed-form zone arithmetic.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const ledger = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const labels = ['C','X','Y','Z'];
const world = Array.from({length:16}, (_, i) => labels.map((_, j)=> (i >> j) & 1));
const sets = {cube:world, coincident:world.filter(s=>s[1]===s[3]),
              exclusive:world.filter(s=>s[1]+s[3]<=1)};
const all = new Map();
const ids = (...parts)=>parts.join('/');
for (const [support, states] of Object.entries(sets)) {
  for (const metric of ['total','minimum']) {
    for (const route of ['none',...labels]) {
      for (const state of route==='none'?[null]:[0,1]) {
        const actual=states.filter(s=>state===null || s[labels.indexOf(route)]===state);
        const a=[], b=[], d=new Set();
        for (const [c,x,y,z] of actual) {
          const aScore = metric==='total' ? 4*c+6*x+3*y : Math.min(4*c+6*x,3*y);
          const bScore = metric==='total' ? 4*c+2*y+7*z : Math.min(4*c+2*y,7*z);
          a.push(aScore); b.push(bScore); d.add(aScore-bScore);
        }
        const attained=[...d].sort((p,q)=>p-q);
        const min=attained.at(0), max=attained.at(-1), width=max-min;
        const category= min*max<0?'both_signs': min>0?'strict_A':max<0?'strict_B':
                        width===0?'tie':max===0?'weak_B':'weak_A';
        all.set(ids(support,metric,route,state),{audit:route,attained,direction:category,
             marginal:[Math.min(...a)-Math.max(...b),Math.max(...a)-Math.min(...b)],
             metric,n:actual.length,paired:[min,max],state,support,width});
      }
    }
  }
}
assert.equal(ledger.rows.length,all.size);
assert.equal(new Set(ledger.rows.map(r=>ids(r.support,r.metric,r.audit,r.state))).size,all.size);
for (const row of ledger.rows) assert.deepEqual(row,all.get(ids(row.support,row.metric,row.audit,row.state)));
assert.equal(ledger.audits.length,24);
assert.equal(new Set(ledger.audits.map(r=>ids(r.support,r.metric,r.audit))).size,24);
for (const a of ledger.audits) {
  assert.ok(labels.includes(a.audit));
  const branches=[0,1].map(s=>all.get(ids(a.support,a.metric,a.audit,s)));
  assert.equal(a.max_width,Math.max(...branches.map(b=>b.paired[1]-b.paired[0])));
  assert.equal(a.determinate,branches.filter(b=>['strict_A','strict_B','tie'].includes(b.direction)).length);
}
console.log('Verified '+all.size+' exact interval rows and 24 separate audit summaries.');
