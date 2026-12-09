import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const [p]=process.argv.slice(2);
const file=(name)=>readFileSync(p+'/'+name+'.csv','utf8').trimEnd().split('\n').slice(1).map(x=>x.split(','));
const scores=new Map(file('scores').map(([name,...rest])=>[name,rest]));
const mass=[8,3,1];
const regimes=[];
function byIntegral(r,x,y) { return Math.abs(x-y)*(2*r+x+y); }
for(const r of [8,16]) for(const speed of [2,4]) for(const a of [0,1,2]) for(const b of [0,1,2]){
  const errors=h=>[0,speed/2,speed].map(pred=>byIntegral(r,pred*h,speed*(a+(h===2?b:0))));
  regimes.push([r,speed,a,b,mass[a],...errors(1),...errors(2)]);
}
assert.deepEqual(file('cells').map(row=>row.map(Number)),regimes);
function encode(n,d){
  let a=n,b=d;while(b) [a,b]=[b,a%b];
  return d===a?String(n/a):String(n/a)+'/'+String(d/a);
}
const measures=[
 ['population24',[4,4,4],1],['independent24',[2,2,2],1],
 ['informative24',[1,2,4],1],['no_halt24',[0,2,4],1],
 ['next_observation',[4,4,4],0],['halt24',[4,0,0],1],
 ['halt48',[4,0,0],2],['population48',[4,4,4],2],['ipw24',[4,4,4],1]];
for(const [name,quarters,h] of measures){
  let den=0, sums=[0,0,0];
  for(const x of regimes){
    const w=quarters[x[2]]*x[4], j=h===2||(!h&&!x[2])?8:5;
    den+=w;
    sums=sums.map((s,k)=>s+w*x[j+k]);
  }
  assert.deepEqual(scores.get(name),[encode(den,4),...sums.map(n=>encode(n,den))]);
}
assert.equal(scores.size,measures.length);
console.log('36 complete design cells and all 9 exact score rows verified');
