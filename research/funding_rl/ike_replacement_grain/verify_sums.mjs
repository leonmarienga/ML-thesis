import fs from 'node:fs';
import assert from 'node:assert/strict';
const matrix=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8').trimEnd().split('\n').slice(1).map(s=>s.split(','));
const sum=(r,c)=>r.map(v=>BigInt(v[c])).reduce((a,b)=>a+b,0n);
const m=matrix('CRS_T19.csv'),d=matrix('DRF_APP_A.csv');
assert.deepEqual([m.length,sum(m,1),d.length,sum(d,2),sum(d,3)],[29,441280673n,6,4885n,4929n]);
console.log('Independent integer readback matches both tables.');
