// Node.js: node replay.cjs
// Two zones, one dispatch window, at most two fictional kits. Probabilities in tenths.
const N=184,D=10*N;
const plans=[
 [[10,0,0,0],[10,0,0,0]],
 [[0,10,0,0],[0,10,0,0]],
 [[0,0,9,1],[0,0,2,8]],
 [[0,0,4,6],[0,0,8,2]]
]; // each regime: A-only, B-only, both, neither
const scenarios=[["No cap",D],["Neither at most 25%",D/4],["Neither prohibited",0]];
const best=scenarios.map(()=>({score:-1,count:0,w:null})); let checked=0;
function metrics(w) {
 let floor=D, both=D, none=0;
 for(let j=0;j<2;j++){
  const v=[0,0,0,0];
  for(let i=0;i<4;i++)for(let k=0;k<4;k++)v[k]+=w[i]*plans[i][j][k];
  if(v.reduce((a,b)=>a+b,0)!==D) throw Error("probability mass");
  floor=Math.min(floor,v[0]+v[2],v[1]+v[2]);
  both=Math.min(both,v[2]); none=Math.max(none,v[3]);
 }
 return {score:floor,both,none};
}
for(let a=0;a<=N;a++)for(let b=0;b<=N-a;b++)for(let p=0;p<=N-a-b;p++){
 const w=[a,b,p,N-a-b-p]; const m=metrics(w);checked++;
 for(let j=0;j<3;j++)if(m.none<=scenarios[j][1]){
  if(m.score>best[j].score)best[j]={...m,count:1,w};
  else if(m.score===best[j].score)best[j].count++;
 }
}
const results=best.map((b,i)=>({name:scenarios[i][0],...b}));
const expected=[null,[37,37,40,70],[92,92,0,0]];
// No-cap optimum isn't representable at resolution 184; certificate brackets it.
// The nearest mixture is checked by the adjacent candidate and exact integer upper bound.
const upper=[32*D/55,101*D/184,D/2]; // 101/184 = 0.548913...
if(checked!==(N+1)*(N+2)*(N+3)/6)throw Error("simplex count");
for(let i=0;i<3;i++){
 if(best[i].score!==Math.floor(upper[i]))throw Error("certificate mismatch "+JSON.stringify(results));
 if(i>0 && JSON.stringify(best[i].w)!==JSON.stringify(expected[i]))throw Error("weight mismatch");
}
const pure=plans.map((_,i)=>metrics(plans.map((_,j)=>i===j?N:0)));
const result={denominator:D,weightsDenominator:N,checked,results,pure};
console.log(JSON.stringify(result,null,2));
