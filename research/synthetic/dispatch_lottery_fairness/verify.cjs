// Node.js: node verify.cjs (analytical certificate; no search or simulator import)
const data=require("./RESULTS.json");
const e=(a,b)=>{if(a!==b)throw Error([a,b])};
const N=BigInt(data.weightsDenominator), D=10n*N;
e(BigInt(data.checked),(N+1n)*(N+2n)*(N+3n)/6n);
const caps=[D,D/4n,0n],min=(a,b)=>a<b?a:b;
for(let i=0;i<3;i++){
 const row=data.results[i], [a,b,p,q]=row.w.map(BigInt);
 e(a+b+p+q,N);
 // Worst success of balanced plans is bounded by mixing the two regimes 6:5.
 const z=min(9n*p+4n*q,2n*p+8n*q), t=p+q;
 const missing=10n*t-z, score=10n*min(a,b)+z;
 if(11n*z>64n*t || missing>caps[i]) throw Error("infeasible");
 // sum of local marginals yields floor <= (D-10t)/2+64t/11;
 // missing >= 46t/11 forces t <= 11*cap/46.
 const numerator=min(46n*N,11n*caps[i]);
 const bound=(D*46n*11n+2n*9n*numerator)/(2n*46n*11n);
 e(score,bound);
 e(BigInt(row.score),score);e(BigInt(row.both),z);e(BigInt(row.none),missing);
}
console.log("Three exact integer upper bounds are attained; mass/count checked.");
