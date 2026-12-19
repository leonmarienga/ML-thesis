function evaluate(){
 const arms=[
 {name:'Human-only second look',scores:[['feasible',60,16],['infeasible',0,4],['timeout',null,4]]},
 {name:'Human–AI second look',scores:[['feasible',75,16],['missing',null,2],['timeout',null,6]]}
 ];
 const ar=arms.map(a=>{
 const n=a.scores.reduce((s,r)=>s+r[2],0), k=a.scores.filter(r=>r[1]!==null).reduce((s,r)=>s+r[2],0), total=a.scores.reduce((s,r)=>s+(r[1]??0)*r[2],0);
 return {name:a.name,n,known:k,missing:n-k,observed_sum_points:total,observed_mean_pct:total/k,assigned_lower_pct:total/n,assigned_upper_pct:(total+100*(n-k))/n};
 });
 const [h,a]=ar;
 const complete=a.observed_mean_pct-h.observed_mean_pct;
 const lo=a.assigned_lower_pct-h.assigned_upper_pct,hi=a.assigned_upper_pct-h.assigned_lower_pct;
 // Enumerate attainable total missing score points at grid {0,25,50,75,100}.
 function totals(m){
  let s=new Map([[0,1]]);
  for(let i=0;i<m;i++){
   const t=new Map();
   for(const [val,mult] of s)for(const v of [0,25,50,75,100])t.set(val+v,(t.get(val+v)??0)+mult);
   s=t;
  }
  return s;
 }
 let min=Infinity,max=-Infinity,signs={negative:0,zero:0,positive:0};
 for(const [x,n] of totals(h.missing))for(const [y,k] of totals(a.missing)){
  const delta=a.observed_sum_points+y-h.observed_sum_points-x;
  min=Math.min(min,delta);max=Math.max(max,delta);signs[delta<0?'negative':delta>0?'positive':'zero']+=n*k;
 }
 const examples=[[100,0],[60,0],[50,25]].map(([mu_h,mu_a])=>({human_missing_mean_pct:mu_h,hybrid_missing_mean_pct:mu_a,effect_pp:(a.observed_sum_points+a.missing*mu_a-h.observed_sum_points-h.missing*mu_h)/24}));
 if(Math.abs(min/24-lo)>1e-12||Math.abs(max/24-hi)>1e-12||Object.values(signs).reduce((p,q)=>p+q,0)!==5**12||complete!==27||examples[0].effect_pp>=0||examples[1].effect_pp!==0||examples[2].effect_pp<=0)throw Error('fixture discrepancy');
 return {scope:'fictional one-case-per-assigned-unit example, no participant data',arms,summary:ar,complete_case_contrast_pp:complete,assigned_effect_bounds_pp:[min/24,max/24],missing_mean_examples:examples,grid_sign_counts:signs,max_grid_assignments:5**12};
}
console.log(JSON.stringify(evaluate(),null,2));
