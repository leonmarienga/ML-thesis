const fs=require('node:fs');
function main(d){
 const outputs=[];
 for(let seed=1;seed<=d.replicates;seed++){
   const trainByRegime=[];
   for(const regime of d.regimes){
    let state=seed+872013;
    function uni(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/2**32-.5;}
    const sums=[0,0,0],counts=[0,0,0], h=[];
    for(let episode=0;episode<d.groups;episode++){
      const shock=.40*uni();
      const sign=regime==="homogeneous"?0:regime==="sector_shift"&&episode>=d.train?-1:1;
      const rates=d.sectorEffects.map(f=>1+shock+sign*f);
      if(episode<d.train){
        [4,2,1].forEach((n,k)=>{for(let i=0;i<n;i++){counts[k]++;sums[k]+=rates[k]+.24*uni();}});
      } else {
        const mix=d.fixedMixes[(episode-d.train)%d.fixedMixes.length];
        const realized=rates.map(r=>r+.24*uni());
        h.push([mix,mix.reduce((s,x,k)=>s+x*realized[k],0)]);
      }
    }
    const sum=v=>v.reduce((a,b)=>a+b,0);
    const g=sum(sums)/sum(counts);
    const estimates=[counts.map(()=>g),counts.map((c,k)=>sums[k]/c),counts.map((c,k)=>(sums[k]+d.shrink*g)/(c+d.shrink))];
    trainByRegime.push(estimates);
    const mae=estimates.map(p=>sum(h.map(([mix,y])=>Math.abs(y-sum(mix.map((x,k)=>x*p[k])))))/h.length);
    outputs.push({seed,regime,mae:mae.map(x=>+x.toFixed(9))});
   }
   if(JSON.stringify(trainByRegime[1])!==JSON.stringify(trainByRegime[2]))throw Error("held shift affected fit");
 }
 return outputs;
}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const out=main(read('DESIGN.json')).map(x=>[x.seed,x.regime,...x.mae]);
require('node:assert/strict').deepEqual(out,read('RESULTS.json'));
