'use strict';
const fs=require('node:fs'), path=require('node:path'), A=require('node:assert/strict');
const dir=process.argv[2], read=n=>fs.readFileSync(path.join(dir,n),'utf8');
const lines=read('published_kusd.csv').trim().split('\n').map(l=>l.split(','));
A.equal(lines.length,49);
const header=lines.shift(); const cols=header.slice(3);
A.deepEqual(cols,Array.from({length:10},(_,i)=>String(2005+i)).concat(['non_declaration','printed_total']));
const rows=new Map();
for(const [table,entity,kind,...raw] of lines){
 const k=[table,entity,kind].join(':');
 A.ok(!rows.has(k)&&raw.length===12&&raw.every(s=>/^\d+$/.test(s)));
 rows.set(k,raw.map(Number));
}
for(const [table,count] of [['10',19],['25',5]]){
 for(const kind of ['obligation','expenditure']){
  const total=rows.get(`${table}:Total:${kind}`);
  const cells=[...rows].filter(([k])=>k.startsWith(table+':')&&k.endsWith(':'+kind)&&!k.includes(':Total:')).map(a=>a[1]);
  A.equal(cells.length,count-1);
  for(let j=0;j<12;j++)A.equal(total[j],cells.reduce((s,r)=>s+r[j],0));
  for(const row of [...cells,total])A.equal(row[11],row.slice(0,11).reduce((s,v)=>s+v,0));
 }
}
for(const k of ['obligation','expenditure'])A.deepEqual(rows.get('10:Defense:'+k),rows.get('25:Total:'+k));
const p=JSON.parse(read('reconciliation.json'));
const diff=rows.get('10:Total:obligation').map((x,i)=>x-rows.get('10:Total:expenditure')[i]);
A.deepEqual(diff,[0,0,0,0,0,0,803,0,15788,69,37,16697]);
A.deepEqual(Object.fromEntries(cols.map((x,i)=>[x,diff[i]])),p.reported_obligation_minus_expenditure_kusd);
A.equal(p.matching_printed_cells,617);
A.deepEqual(p.cross_table_equalities,{'2_to_10':19,'5_to_10':22,'10_to_25':24});
A.deepEqual([p.declaration_ids,p.signed_postings,p.admitted_event_labels],[0,0,0]);
console.log('48 published rows reconciled; 65 repeated cross-table cells; no declaration or signed-action labels.');
