const inputs={FOS:{n:133,t:125163830},DFA:{n:25,t:195849463}};
const thresholds=[100000,1000000,50000000,200000000,500000000,1000000000];
// Whole-dollar nonnegative decompositions consistent with the displayed aggregate.
function bounds(n,t,k){
 return [t>n*(k-1)?1:0,Math.min(n,Math.floor(t/k))];
}
function witness(n,t,k,h){
 const out=Array.from({length:n},(_,i)=>i<h?k:0);
 let rest=t-h*k;
 if(rest<0)throw Error("overcommit");
 if(h>0)out[0]+=rest;
 else for(let i=0;i<n&&rest;i++){out[i]=Math.min(rest,k-1);rest-=out[i];}
 if(out.reduce((a,b)=>a+b,0)!==t||out.filter(x=>x>=k).length!==h)throw Error("invalid witness");
 return out;
}
function enumerate(n,t,prefix,fn){
 if(n===1){fn([...prefix,t]);return;}
 for(let i=0;i<=t;i++)enumerate(n-1,t-i,[...prefix,i],fn);
}
let toy=0;
for(let n=1;n<=5;n++)for(let t=0;t<=12;t++)for(let k=1;k<=8;k++){
 let lo=n, hi=0;
 enumerate(n,t,[],a=>{let h=a.filter(x=>x>=k).length;lo=Math.min(lo,h);hi=Math.max(hi,h);});
 if(JSON.stringify(bounds(n,t,k))!==JSON.stringify([lo,hi]))throw Error("enumeration disagreement");
 toy++;
}
const out={units:"published snapshot dollars; hypothetical decompositions",checks:toy, types:{}};
for(const [type,{n,t}] of Object.entries(inputs)){
 const h=(n+1)/2;
 const medMax=Math.floor(t/h);
 const maximal=[...Array(n-h).fill(0),...Array(h-1).fill(medMax),t-(h-1)*medMax];
 const concentrated=[...Array(n-1).fill(0),t];
 if(maximal[h-1]!==medMax||concentrated[h-1]!==0||maximal.reduce((a,b)=>a+b,0)!==t)throw Error("median check");
 out.types[type]={count:n,reported_usd:t,total_divided_by_count_usd:t/n,median_bounds_usd:[0,medMax],
   count_at_or_above:Object.fromEntries(thresholds.map(k=>{
      const [lo,hi]=bounds(n,t,k);
      witness(n,t,k,lo);witness(n,t,k,hi);
      return [k,[lo,hi]];
   }))};
}
console.log(JSON.stringify(out,null,2));
