"use strict";
const DEMAND=[8,4,4], QUOTA=[4,2,2], PARTS={ab:[[0,1],[2]],bc:[[0],[1,2]]};
const sum=a=>a.reduce((x,y)=>x+y,0);
function audit(part,stock,b,r) {
  if (!Object.hasOwn(PARTS,part)||![6,8,10].includes(stock)||![0,1,2].includes(b)||!Array.isArray(r)||r.length!==2||!r.every(x=>Number.isSafeInteger(x)&&x>=0)||sum(r)>stock) return null;
  const groups=PARTS[part],cap=[8,b,4],lo=[],hi=[];
  let possible=true,coarse=true;
  for(let k=0;k<2;k++){
    const group=groups[k],n=r[k],total=sum(group.map(i=>cap[i]));
    if(n>total)return null;
    coarse=coarse&&2*n>=sum(group.map(i=>DEMAND[i]));
    possible=possible&&n>=sum(group.map(i=>QUOTA[i]))&&group.every(i=>cap[i]>=QUOTA[i]);
    for(const i of group){lo[i]=Math.max(0,n-total+cap[i]);hi[i]=Math.min(cap[i],n);}
  }
  return {status:lo.every((x,i)=>x>=QUOTA[i])?"Guaranteed":possible?"Unresolved":"Infeasible",coarse,lo,hi};
}
if(typeof module!=="undefined")module.exports={audit,PARTS,QUOTA};
if(typeof document!=="undefined"){
 const el=s=>document.getElementById(s), form=el("form");
 function render(){
   const result=audit(el("part").value,Number(el("stock").value),Number(el("cap").value),["first","second"].map(id=>el(id).valueAsNumber));
   el("label1").textContent=el("part").value==="ab"?"District AB":"District A";
   el("label2").textContent=el("part").value==="ab"?"District C":"District BC";
   el("status").textContent=result?result.status:"Invalid receipt";
   el("coarse").textContent=result?(result.coarse?"The district totals pass the 50% floor.":"The district totals fail the 50% floor."):"Check that whole receipts do not exceed stock or district capacity.";
   el("note").textContent=result?({Guaranteed:"All compatible allocations meet the community floor.",Unresolved:"Both passing and failing community allocations fit these totals.",Infeasible:"No compatible allocation meets the community floor."}[result.status]):"No coverage verdict is shown.";
   el("rows").replaceChildren();
   if(result)for(let i=0;i<3;i++){
     const row=document.createElement("tr"),name=document.createElement("th");name.scope="row";name.textContent="ABC"[i];row.append(name);
     for(const v of [DEMAND[i],QUOTA[i],result.lo[i]+"–"+result.hi[i]]){const c=document.createElement("td");c.textContent=v;row.append(c);}
     el("rows").append(row);
   }
   el("bounds").hidden=!result;
 }
 form.addEventListener("input",render);
 form.addEventListener("submit",e=>{e.preventDefault();render();});
 render();
}
