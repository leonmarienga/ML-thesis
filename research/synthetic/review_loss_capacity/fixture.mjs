// All probabilities in integer percent; expected losses scaled by 10,000.
const cases = [
  // id, event risk, (sensitivity, specificity) under nominal and shifted reviews
  ['A',10, [90,99], [70,98]],
  ['B',12, [95,99], [44,92]],
  ['C',45, [97,75], [65,80]],
  ['D',55, [96,75], [75,90]],
  ['E', 3, [90,85], [65,80]],
  ['F',25, [92,96], [83,85]],
];
const budget = 2, fn = 8, fp = 1;
const bit = (m,i) => !!(m & (1 << i));
const count = m => cases.filter((_,i)=>bit(m,i)).length;
const names = m => cases.filter((_,i)=>bit(m,i)).map(c=>c[0]).join('') || 'none';
const auto = p => fn*p > fp*(100-p); // alert only if less loss
const baseline = cases.reduce((z,[,p]) => z+100*Math.min(fn*p,fp*(100-p)),0);
const review = (p,[s,t]) => fn*p*(100-s) + fp*(100-p)*(100-t);
const scores = Array.from({length:1<<cases.length},(_,m)=>m).filter(m=>count(m)<=budget)
  .map(m=>[m,...[2,3].map(k=>cases.reduce((z,c,i)=>z+(bit(m,i)?review(c[1],c[k]):100*Math.min(fn*c[1],fp*(100-c[1]))),0))]);
// Crosscheck every feasible plan by enumerating the full joint outcome/decision states.
const den = 10000n ** BigInt(cases.length);
for (const [m,...pair] of scores) for (const [regime, direct] of pair.entries()) {
  let mass=0n, total=0n;
  function traverse(i,w,L) {
    if(i===cases.length) { mass+=w; total+=w*BigInt(L); return; }
    const c=cases[i];
    for (const y of [false,true]) for(const a of [false,true]) {
      const base=y?c[1]:100-c[1];
      const [s,t]=c[regime+2];
      const alert=bit(m,i)?(y?s:100-t):100*Number(auto(c[1]));
      traverse(i+1,w*BigInt(base*(a?alert:100-alert)),L+(y&&!a?fn:!y&&a?fp:0));
    }
  }
  traverse(0,1n,0);
  if(mass!==den || total*10000n!==BigInt(direct)*den) throw Error('enumeration mismatch');
}
const best = objective => [...scores].sort((a,b)=>objective(a)-objective(b)||count(a[0])-count(b[0])||a[0]-b[0])[0];
const rank = f => [...cases.keys()].sort((i,j)=>f(cases[i][1])-f(cases[j][1])||i-j).slice(0,budget)
  .reduce((m,i)=>m|(1<<i),0);
const get=m=>scores.find(s=>s[0]===m);
const rows = [
 ['Automatic only',get(0)],
 ['Closest to 0.5',get(rank(p=>Math.abs(p-50)))],
 ['Closest to automatic threshold',get(rank(p=>Math.abs((fn+fp)*p-100*fp)))],
 ['Minimum nominal loss',best(r=>r[1])],
 ['Minimum worst loss across scenarios',best(r=>Math.max(r[1],r[2]))],
];
const priceRows=[0,1000,2000,3000,4000,5000,6000].map(cost=>{
  const choice=best(r=>Math.max(r[1],r[2])+cost*count(r[0]));
  return [cost,names(choice[0]),choice[1]+cost*count(choice[0]),choice[2]+cost*count(choice[0])];
});
if(scores.length!==22 || get(0).slice(1).some(v=>v!==baseline)) throw Error('scope');
const result={baseline,scored:scores.length,rows:rows.map(([k,[m,n,s]])=>[k,names(m),n,s]),priceRows,all:scores.map(([m,n,s])=>[names(m),n,s])};
console.log(JSON.stringify(result,null,2));
