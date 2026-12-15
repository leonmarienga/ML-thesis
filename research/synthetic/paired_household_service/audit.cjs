const {strict:a}=require('node:assert');
const published=require('./results.json');
const members=[0,1,2,3], local=new Map();
for(let k=0;k<=4;k++){
  const unserved=members.slice(k);
  const subsets=Array.from({length:1<<unserved.length},(_,m)=>unserved.filter((_,i)=>(m>>i)&1));
  for(const xs of subsets) for(const ys of subsets){
    const key=[k,xs.length,ys.length].join(',');
    if(!local.has(key)) local.set(key,new Set());
    local.get(key).add(k+xs.filter(v=>ys.includes(v)).length);
  }
}
let checks=0;
for(const [key,result] of Object.entries(published.cells)){
  const [budget,overhead]=key.split(':').map(Number);
  const rows=[];
  for(const [x,xworld] of local) for(const [y,yworld] of local){
    const [kx,ax,bx,ky,ay,by]=[...x.split(','),...y.split(',')].map(Number);
    if(kx+ky+ax+ay>4||kx+ky+bx+by>4)continue;
    const [ux,uy]=[kx+kx+ax+bx,ky+ky+ay+by];
    const handling=ux+uy+overhead*(kx+ky);
    if(handling>budget)continue;
    const floors=[...xworld].flatMap(xx=>[...yworld].map(yy=>Math.min(xx,yy)));
    rows.push({units:ux+uy,minimum_zone_units:Math.min(ux,uy),
      guaranteed_minimum_pairs:Math.min(...floors),possible_minimum_pairs:Math.max(...floors),
      handling,plan:[kx,ax,bx,ky,ay,by]});
  }
  checks+=rows.length;
  a.equal(result.fits,rows.length);
  if(key==='12:2') a.ok(rows.length<=published.stock_feasible_plans);
  if(key==='8:0') a.equal(rows.length,published.stock_feasible_plans);
  function best(field){
    let t=rows;
    for(const [get,extreme] of [[z=>z[field],Math.max],[z=>z.units,Math.max],
      [z=>z.handling,Math.min],...members.concat(4,5).map(i=>[z=>z.plan[i],Math.min])]){
      const v=extreme(...t.map(get));
      t=t.filter(z=>get(z)===v);
    }
    a.equal(t.length,1);
    return t[0];
  }
  a.deepEqual(result.baseline,best('minimum_zone_units'));
  a.deepEqual(result.guarantee,best('guaranteed_minimum_pairs'));
  a.deepEqual(result.possible,best('possible_minimum_pairs'));
  const all=[...new Set(rows.map(z=>z.units))].sort((a,b)=>b-a);
  let frontier=[], mx=-1;
  for(const x of all){
    const y=Math.max(...rows.filter(q=>q.units===x).map(q=>q.guaranteed_minimum_pairs));
    if(y>mx){frontier.unshift([x,y]);mx=y;}
  }
  a.deepEqual(frontier,result.frontier);
}
a.equal(Object.keys(published.cells).length,21);
console.log(`Explicit recipient sets verified ${local.size} local decisions and ${checks} feasible decision/budget pairs.`);
