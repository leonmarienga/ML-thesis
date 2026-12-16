const assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const saved=require('./summary.json'), keys=['greedy','high','reserve','rank','oracle'], ids='ABCDEF';
const positive=x=>'ACE'.includes(x), prefix=new Map();
let checks=0;
for(const alt of ['high','drift']){
 const scores=alt==='high'?[90,95,75,65,40,20]:[80,55,75,65,40,20];
 const score=x=>scores[ids.indexOf(x)], isTop=x=>(alt==='high'?'AB':'AC').includes(x);
 const ledger=[], sums=Object.fromEntries(keys.map(k=>[k,{all:{},early:{},late:{},spread:{}}]));
 for(let r=0;r<720;r++){
   const available=[...ids];let order='', n=r;
   for(const fact of [120,24,6,2,1,1]){order+=available.splice(Math.floor(n/fact),1)[0];n%=fact;}
   const seen={greedy:'',high:'',reserve:''};
   for(let i=0;i<order.length;i++){
     const x=order[i], pts=score(x);
     for(const key of Object.keys(seen)){
       const previous=seen[key], eligible=pts>=60;
       const enough=key==='high'?pts>=85:key!=='reserve'?eligible:eligible&&
         (i>=4||!previous.length||pts>=85||[...previous].some(v=>score(v)>=85));
       const take=previous.length<2&&enough;
       const information=key+':'+[...order.slice(0,i+1)].map(score).join(',');
       if(prefix.has(information))assert.equal(prefix.get(information),take);
       else prefix.set(information,take);
       if(take)seen[key]+=x;
     }
   }
   seen.rank=[...order].filter(isTop).join('');
   seen.oracle=[...order].filter(positive).slice(0,2).join('');
   const topN=[...order.slice(0,3)].filter(isTop).length;
   const stratum=['late','spread','early'][topN], hits=x=>[...x].filter(positive).length;
   for(const k of keys){
     const count=seen[k].length,h=hits(seen[k]), diff=h-hits(seen.rank);
     assert(count<=2);
     for(const target of ['all',stratum]){
       const a=sums[k][target];
       const metrics={orders:1,reviews:count,hits:h,false:count-h,misses:3-h,
         ['review'+count]:1,['hit'+h]:1,wins:Number(diff>0),ties:Number(diff===0),losses:Number(diff<0)};
       for(const [m,v] of Object.entries(metrics))a[m]=(a[m]??0)+v;
     }
     checks++;
   }
   ledger.push([order,...keys.map(k=>seen[k])]);
 }
 assert.equal(new Set(ledger.map(a=>a[0])).size,720);
 for(const k of keys)assert.deepEqual(['early','late','spread'].map(g=>sums[k][g].orders),[144,144,432]);
 assert.deepEqual(sums,saved[alt].summaries);
 assert.equal(createHash('sha256').update(JSON.stringify(ledger)).digest('hex'),saved[alt].ledger_sha256);
}
console.log(checks+' policy/ordering cells matched; '+prefix.size+' distinct score-only decision prefixes checked');
