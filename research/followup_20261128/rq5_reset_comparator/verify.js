const fs=require('node:fs'), a=require('node:assert/strict');
const {cases}=JSON.parse(fs.readFileSync('cases.json','utf8'));
const results=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
let tested=0;
for(const [k,stock,d,cap,w] of cases){
  const rec=results.find(o=>o.case===k);
  const limit=d.map((x,i)=>Math.min(x,cap[i]));
  let frontier=[[]];
  for(let units=0;units<=stock;units++){
    const start=units===0?[Array(d.length).fill(0)]:frontier.at(-1);
    if(units===0){frontier=[start];continue;}
    const children=new Map;
    for(const p of start) for(let i=0;i<d.length;i++) if(p[i]<limit[i]){
      const v=p.slice();v[i]++;children.set(v.join(),v);
    }frontier.push([...children.values()]);
  }
  const cand=frontier.flat();
  const total=v=>v.reduce((s,x)=>s+x,0);
  const value=v=>[...v.map((x,i)=>x/d[i]).sort((x,y)=>x-y),total(v.map((x,i)=>x*w[i])),total(v),...v.map(x=>-x)];
  const order=(x,y)=>{const b=value(y); for(const [i,v] of value(x).entries()) if(v!==b[i]) return b[i]-v; return 0;};
  a.equal(cand.length,rec.candidate_count); tested+=cand.length;
  a.deepEqual(cand.sort(order)[0],rec.comparator.plan);
  for(const m of [rec.comparator,rec.greedy]){
    a(cand.some(v=>v.join()===m.plan.join()));
    a.equal(total(m.plan),m.total);
    const [n,z=1]=m.minimum.split('/').map(Number);
    a.equal(value(m.plan)[0],n/z);
  }
}
console.log('Independently verified '+tested+' feasible case-plans.');
