// Fictional finite-population planning diagnostic; never writes historical labels.
import {readFileSync} from 'node:fs';
export function evaluate(s) {
  const {population:n,quantity:q,unit_price:r,fixed:f,threshold:t}=s;
  const cost=q.flatMap(x=>r.map(y=>f+x*y));
  const classes=cost.map(x=>Number(x>=t));
  // Decision bit in each of LL, LH, HL, HH.
  const policies={none:[0,15],quantity:[0,3,12,15],rate:[0,5,10,15],both:Array.from({length:16},(_,i)=>i)};
  const loss=(a,c,m,w)=>a===c?0:(a===1?w:m);
  const catalog=[];
  for(const Q of s.high_count_grid)for(const R of s.high_count_grid) {
    const lo=Math.max(0,Q+R-n),hi=Math.min(Q,R);
    const cells=h=>[n-Q-R+h,R-h,Q-h,h];
    for(const M of s.miss_costs) {
      const point=Object.fromEntries(Object.entries(policies).map(([k,masks])=>[k,Math.min(...masks.map(b=>Math.max(...[lo,hi].map(h=>cells(h).reduce((sum,x,i)=>sum+x*loss((b>>i)&1,classes[i],M,s.false_alarm),0)))))]));
      // Verification uses enumerated overlap of concrete high-unit sets,
      // then derives information classes rather than reusing bit masks.
      const allocations=[];
      for(let mask=0;mask<2**n;mask++){
        const units=Array.from({length:n},(_,i)=>[i<Q?1:0,(mask>>i)&1]);
        if(units.reduce((a,x)=>a+x[1],0)===R)allocations.push(units);
      }
      const category={none:()=>0,quantity:(x,y)=>x,rate:(x,y)=>y,both:(x,y)=>2*x+y};
      for(const [k,group] of Object.entries(category)){
        const g=1+Math.max(...[0,1].flatMap(x=>[0,1].map(y=>group(x,y))));
        let alt=Infinity;
        for(let b=0;b<2**g;b++){
          let worst=0;
          for(const units of allocations){
            let v=0;
            for(const [x,y] of units){
              const flag=Boolean(b & (1<<group(x,y)));
              const high=f+q[x]*r[y]>=t;
              if(flag&&!high)v+=s.false_alarm;
              if(!flag&&high)v+=M;
            }
            worst=Math.max(worst,v);
          }
          alt=Math.min(alt,worst);
        }
        if(point[k]!==alt)throw Error('enumeration mismatch');
      }
      catalog.push({Q,R,miss:M,high_count:[lo,hi],minimax_loss_over_ten:point});
    }
  }
  const counts={quantity:0,rate:0,tie:0,both_zero:0,quantity_improves_none:0,rate_improves_none:0};
  for(const {minimax_loss_over_ten:v} of catalog){
    counts[v.quantity<v.rate?'quantity':v.rate<v.quantity?'rate':'tie']++;
    counts.both_zero+=!v.both;
    counts.quantity_improves_none+=v.quantity<v.none;
    counts.rate_improves_none+=v.rate<v.none;
  }
  return {cost,classes,counts,catalog};
}
if (typeof process!=='undefined' && process.argv[2]) console.log(JSON.stringify(evaluate(JSON.parse(readFileSync(process.argv[2],'utf8'))),null,2));
