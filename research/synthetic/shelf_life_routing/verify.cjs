const fs=require('node:fs'),z=require('node:zlib'),a=require('node:assert/strict');
const rows=z.gunzipSync(fs.readFileSync('cells.jsonl.gz')).toString('utf8').trim().split('\n').map(JSON.parse);
const keys=['expiry_far_first','expiry_near_first','nominal','expected','worst_zone'];
const sums=Object.fromEntries(keys.map(k=>[k,{ship:0,nominal:0,expected4:0,worst_zone:0,stress:0,stress_worst_zone:0,worst_lt_planned:0}]));
let plans=0, checks=0, expected_vs_robust_tradeoff=0, near_first_dominance_checks=0, expected_strict_stress_losses=0;
for(const r of rows){
 const {expiry,far_nominal:t,delay:d,margin:m,p4:p}=r;
 function metrics(x) {
   const scores=[t,t+d,t+d+2].map(f=>{
      const near=expiry.filter((e,i)=>x[i]==='N' && e-1>=m).length;
      const far=expiry.filter((e,i)=>x[i]==='F' && e-f>=m).length;
      return [near,far];
   });
   const total=ss=>ss[0]+ss[1];
   const [normal,late]=scores;
   return {scores, metrics:[total(normal),Math.min(...normal),(4-p)*total(normal)+p*total(late),
       Math.min(...normal,...late),-x.replaceAll('H','').length]};
 }
 const all=[];
 const nearFirst=metrics('NN'+'F'.repeat(expiry.length-2));
 for (let ix=0;ix<3**expiry.length;ix++){
   const x=ix.toString(3).padStart(expiry.length,'0').replaceAll('0','F').replaceAll('1','N').replaceAll('2','H');
   if (x.replaceAll(/[^F]/g,'').length<=2 && x.replaceAll(/[^N]/g,'').length<=2) {
     const e=metrics(x); all.push(e.metrics);
     e.scores.forEach((ss,i)=>{
       const best=nearFirst.scores[i];
       a.ok(best[0]+best[1]>=ss[0]+ss[1]);
       a.ok(Math.min(...best)>=Math.min(...ss));
       near_first_dominance_checks++;
     });
   }
 }
 a.equal(all.length,r.feasible); plans+=all.length;
 const orders={nominal:[0,1,4],expected:[2,4],worst_zone:[3,2,4]};
 for(const k of keys){
    const e=r.policies[k]; const s=metrics(e.plan);
    a.deepEqual(s.scores,e.scores); a.deepEqual(s.metrics,e.metrics);
    if(k in orders) for(const v of all){
      const first=orders[k].find(j=>s.metrics[j]!==v[j]);
      if(first!==undefined) a.ok(s.metrics[first]>v[first]);
    }
    const x=sums[k], y=e.scores[2], q=s.metrics;
    x.ship-=q[4];x.nominal+=q[0];x.expected4+=q[2];x.worst_zone+=q[3];x.stress+=y[0]+y[1];
    x.stress_worst_zone+=Math.min(...y);x.worst_lt_planned+=Number(Math.min(...y)<q[3]);checks++;
 }
 expected_strict_stress_losses+=Number(nearFirst.scores[2][1]>r.policies.expected.scores[2][1]);
 const e=r.policies.expected.metrics,w=r.policies.worst_zone.metrics;
 expected_vs_robust_tradeoff+=Number(e[2]>w[2]&&e[3]<w[3]);
}
a.equal(rows.length,64);a.equal(checks,320);
console.log(JSON.stringify({cells:rows.length,plans,checks,near_first_dominance_checks,expected_vs_robust_tradeoff,expected_strict_stress_losses,sums},null,2))
