// Independent direct clock enumeration, not a graph or reuse of Python output.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const rows=JSON.parse(fs.readFileSync(process.argv[2]||'RESULTS.json','utf8'));
const sceneKeys=new Set();
assert.equal(rows.length,240);
for (const row of rows) {
  const {ab_blocked:b,detour:g,da_plus:d,report:m,rule:r}=row;
  assert.ok(typeof b==='boolean' && ['nominal','DB_plus1','AD_blocked'].includes(g));
  assert.ok([0,1].includes(d) && ['direct','detour','receipt','issue_diagnostic'].includes(r));
  assert.ok(['["none",null,null]','["closed",3,3]','["closed",4,4]','["closed",3,5]','["open",4,4]'].includes(JSON.stringify(m)));
  const key=JSON.stringify([b,g,d,m,r]);
  assert.ok(!sceneKeys.has(key)); sceneKeys.add(key);
  const t=4+d;
  const seen=m[2]!==null && m[2]<=t;
  const det=r==='detour'||(m[0]==='closed'&&(r==='issue_diagnostic'||(r==='receipt'&&seen)));
  const first=['DA',0,t-1,t,1,0];
  const l1=[first];
  let q=0, late=0, home=null, driving=3+d;
  if (det && g==='AD_blocked') {
    l1.push(['AD',t,null,null,0,0]);
  } else if (!det && b) {
    l1.push(['AB',t,null,null,0,0]);
  } else {
    if (det) l1.push(['AD',t,t+3,t+4,0,0]);
    const out=det?t+4:t;
    const length=det?(g==='DB_plus1'?6:5):2;
    const complete=out+length+1;
    q=complete<=14?3:0;
    late=3-q;
    home=complete+5;
    l1.push([det?'DB':'AB',out,complete-1,complete,q,late],['BD',complete,home,home,0,0]);
    driving+=length+5+(det?3:0);
  }
  const l2=[first,['AC',t,t+4,t+5,3,0],['CD',t+5,t+11,t+11,0,0]];
  assert.deepEqual(row,{
    ab_blocked:b,detour:g,da_plus:d,report:m,cutoff:t,visible:seen,rule:r,
    route:det?'detour':'direct',delivered:[2,q,3],late:[0,late,0],
    total:5+q,min4:q,drive:driving+13+d,
    status:[home===null?'interrupted':home<=20?'returned':'late_return','returned'],
    legs:[l1,l2]
  });
}
console.log('Independent closed-form ledger agrees on all 240 rows (60 cases × four rules).');
