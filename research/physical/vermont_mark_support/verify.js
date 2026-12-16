const fs=require('node:fs'),assert=require('node:assert/strict');
const x=JSON.parse(fs.readFileSync('source_extract.json')),y=JSON.parse(fs.readFileSync('results.json'));
const byQ=x.table1.map(([id,a,q,l,u])=>({id,a:Math.round(100*Number(a)),q,l:Math.round(10*l),u:Math.round(10*u)})).sort((a,b)=>b.q-a.q);
const ids=a=>a.map(x=>x.id);
let changed=0;
for (let i=0;i<byQ.length;i++) for(let j=i+1;j<byQ.length;j++){
 const a=byQ[i],b=byQ[j]; if(a.q*b.a<b.q*a.a)changed++;
}
assert.deepEqual(ids(byQ),y.absolute_order);
assert.deepEqual(ids([...byQ].sort((a,b)=>b.q*a.a-a.q*b.a)),y.specific_order);
assert.equal(changed,y.pair_order_changes);
const byIn=(z,fn)=>ids(z.filter(fn)).sort();
for (const mode of ['<=1','<1']) {
 const n=mode==='<1';const p=byIn(byQ,x=>x.u<=10),f=byIn(byQ,x=>n?x.l>=10:x.l>10);
 const a=byIn(byQ,x=>!p.includes(x.id)&&!f.includes(x.id));
 for (const [label,g] of [['yes',p],['no',f],['ambiguous',a]])assert.deepEqual(g,[...y.aep_classes[mode][label]].sort());
}
assert.equal(y.gages,45);assert.equal(y.sites,103);
assert.equal(Math.round(100*y.inferred_july_upstream_ft),59178-1866);
console.log('PASS: cross-product ranks and classifications');
