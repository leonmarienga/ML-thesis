import fs from 'node:fs';
const rows=JSON.parse(fs.readFileSync(new URL('./records.json',import.meta.url),'utf8'));
const calc=(rows)=>{
 const result={};
 const interval=({count,pct},wide)=>{
    if(pct==="<1") return [count*100+1,null];
    const m=Math.round(100*Number(pct)), h=wide?100:pct.includes(".")?5:50, num=count*10000;
    return [Math.ceil(num/(m+h)),m<=h?null:Math.floor(num/(m-h))];
 };
 for(const area of ["FL","GA","SC","NC"]){
   const r=rows.filter(x=>x.area===area);
   const iv=r.map(x=>interval(x,false));
   const iw=r.map(x=>interval(x,true));
   const intersect=a=>[Math.max(...a.map(x=>x[0])),Math.min(...a.map(x=>x[1]??Infinity))];
   const all=intersect(iv), omit4=intersect(iv.filter((x,i)=>r[i].report!==4)), wide=intersect(iw);
   result[area]={iv,all,omit4,wide};
 }
 return result;
};
const result=calc(rows);
let n=0;
for(const [area,g] of Object.entries(result)) for(const [j,r] of rows.filter(x=>x.area===area).entries()){
 const ok=d=>r.pct==='<1'?d>100*r.count:Math.abs(1e4*r.count-d*Math.round(+r.pct*100))<=d*(r.pct.includes('.')?5:50);
 const [a,b]=g.iv[j];
 if(!ok(a)||ok(a-1)||(b!==null&&(!ok(b)||ok(b+1)))) throw Error(JSON.stringify(r));
 n++;
}
if(n!==20||!Object.entries(result).every(([a,g])=>a==='NC'?g.all[0]>g.all[1]&&g.wide[0]>g.wide[1]&&g.omit4[0]<=g.omit4[1]:g.all[0]<=g.all[1])) throw Error('Unexpected fixture result');
console.log(JSON.stringify(result,null,2));
