import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const load=(dir,name)=>readFileSync(`${dir}/${name}.csv`,'utf8').trim().split('\n').slice(1).map(x=>x.split(','));
const [folder='primary']=process.argv.slice(2);
const obs=load(folder,'observations'), pairs=load(folder,'pairs');
assert.equal(obs.length,21); assert.equal(pairs.length,20);
let gain=0, lost=0, err=0, j=0, clocks=0, repair=0, min=Infinity, max=0, w3Anchor=0;
pairs.forEach(([p,q,alt,lit,d,g,l,e,jac],i)=>{
  const a=obs[i], b=obs[i+1], ar=+a[7], br=+b[7];
  assert(a[0].endsWith(p)&&b[0].endsWith(q));
  assert.equal((Date.parse(b[5])-Date.parse(a[5]))/60000,+alt);
  assert.equal((Date.parse(b[6])-Date.parse(a[6]))/60000,+lit);
  assert(Math.abs(br-ar-d)<0.000002 && Math.abs(g-l-d)<0.000002);
  assert(+l>0 && +d>0);
  assert(Math.abs((ar-l)/(ar+(+g))-jac)<1e-9);
  assert(Math.abs(Math.abs(+d)-e)<1e-9);
  clocks+=+(alt!==lit); gain+=+g; lost+=+l; err+=+e; j+=+jac;
  min=Math.min(min,+lit); max=Math.max(max,+lit);
});
for(const [part,doc] of [['08_26T03_30','2021-08-26T02:30:00-07:00'],['08_28T21_30','2021-08-28T20:30:00-07:00']]){
  const o=obs.find(([filename])=>filename.includes(part));
  assert(o && Date.parse(doc)===Date.parse(o[6]) && Date.parse(doc)!==Date.parse(o[5]));
  w3Anchor++;
}
for(const o of obs) repair+=+o[8];
assert.equal(w3Anchor,2); assert.equal(clocks,2); assert.equal(repair,6);
assert.equal(min,127); assert.equal(max,4372);
console.log(JSON.stringify({observations:obs.length,transitions:pairs.length,clockChanges:clocks,w3EndpointMatches:w3Anchor,repairs:repair,minGapMinutes:min,maxGapMinutes:max,addedAcres:gain,removedAcres:lost,persistenceMAE:err/pairs.length,persistenceMeanJaccard:j/pairs.length},null,2));
