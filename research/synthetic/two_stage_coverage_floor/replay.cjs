"use strict";

function experiment(){
 const laws={symmetric:[7,1,1,1],left_only_likely:[2,6,1,1],right_only_likely:[2,1,6,1],joint_closure_likely:[3,1,1,5]};
 const states=[[1,1],[1,0],[0,1],[0,0]], curves=[]; let candidates=0;
 for(let x=0;x<=4;x++){
  const first=[x,4-x], early=Math.min(...first);
  const final=states.map(([l,r],i)=>{
   const plans=[];
   for(let a=0;a<=4;a++)for(let b=0;b<=4-a;b++){
    if(a>l*(4-x)||b>r*x)continue;
    candidates++; plans.push({minimum:Math.min(x+a,4-x+b),total:4+a+b,recourse:[a,b]});
   }
   plans.sort((a,b)=>b.minimum-a.minimum||b.total-a.total);
   if(plans[0].minimum!==[4,4-x,x,early][i]||plans[0].total!==[8,8-x,4+x,4][i])throw Error("analytic comparison");
   return plans[0];
  });
  curves.push({first,early,worst:Math.min(...final.map(x=>x.minimum)),final});
 }
 const score=(c,law,key)=>c.final.reduce((s,f,i)=>s+law[i]*f[key],0);
 const policies=Object.entries(laws).flatMap(([name,law])=>[0,1,2].map(floor=>{
  if(law.reduce((a,b)=>a+b)!==10)throw Error("law");
  const choices=curves.filter(c=>c.early>=floor).map(c=>({name,floor,first:c.first,early:c.early,worst:c.worst,min10:score(c,law,"minimum"),total10:score(c,law,"total")}));
  return choices.sort((a,b)=>b.min10-a.min10||b.total10-a.total10||b.early-a.early||a.first[0]-b.first[0])[0];
 }));
 const stress=["left_only_likely","right_only_likely"].flatMap(name=>policies.filter(p=>p.name==="left_only_likely").map(p=>({name,floor:p.floor,first:p.first,min10:score(curves[p.first[0]],laws[name],"minimum")})));
 if(candidates!==70||stress.map(x=>x.min10).join()!=="32,28,24,12,18,24")throw Error("fixture");
 return {laws,states:["both","left only","right only","neither"],candidates,curves,policies,stress};
}

console.log(JSON.stringify(experiment(), null, 2));
