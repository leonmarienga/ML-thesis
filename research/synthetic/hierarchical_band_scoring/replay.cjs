"use strict";
function study(){
 const weights=[[20,8,4,3,3,2],[4,3,18,9,4,2],[6,2,5,3,18,6]];
 const coarse={anchored:[[.66,.19,.15],[.17,.67,.16],[.17,.20,.63]],shifted:[[.45,.46,.09],[.12,.45,.43],[.44,.14,.42]]};
 const conditional={flat:[[.5,.5,.5],[.5,.5,.5],[.5,.5,.5]],refined:[[.80,.65,.60],[.64,.76,.64],[.78,.63,.81]]};
 const N=weights.flat().reduce((a,b)=>a+b,0);
 const top=a=>a.indexOf(Math.max(...a));
 const close=(x,y)=>Math.abs(x-y)<=5e-15;
 const results=[];
 for(const [coarseId,q] of Object.entries(coarse))for(const [withinId,r] of Object.entries(conditional)){
  const totals={joint:0,coarse:0,conditional:0,coarseCorrect:0,fineCorrect:0,parentThresholdBrier:0};
  const perFeature=[];
  weights.forEach((freq,i)=>{
   const f=q[i].flatMap((p,k)=>[p*r[i][k],p*(1-r[i][k])]);
   const collapsed=[f[0]+f[1],f[2]+f[3],f[4]+f[5]];
   if(!close(f.reduce((x,y)=>x+y),1)||collapsed.some((v,k)=>!close(v,q[i][k])))throw Error("simplex");
   perFeature.push({directParent:top(collapsed)+1,parentOfTopChild:(top(f)>>1)+1});
   freq.forEach((count,j)=>{
    const k=j>>1;
    const observedChildWeight=j%2?1-r[i][k]:r[i][k];
    totals.joint-=count*Math.log(f[j]);
    totals.coarse-=count*Math.log(q[i][k]);
    totals.conditional-=count*Math.log(observedChildWeight);
    totals.coarseCorrect+=count*(top(collapsed)===k);
    totals.fineCorrect+=count*(top(f)===j);
    totals.parentThresholdBrier+=count*(collapsed[2]-Number(k===2))**2;
   });
  });
  const average=Object.fromEntries(Object.entries(totals).map(([k,v])=>[k,v/N]));
  if(!close(average.joint,average.coarse+average.conditional))throw Error("score decomposition");
  results.push({coarseId,withinId,perFeature,average});
 }
 if(N!==120||results[0].average.fineCorrect!==results[1].average.fineCorrect||!close(results[0].average.parentThresholdBrier,results[1].average.parentThresholdBrier)||!close(results[1].average.conditional,results[3].average.conditional))throw Error("fixture");
 return {weights,coarse,conditional,N,results};
}
console.log(JSON.stringify(study(),null,2));
