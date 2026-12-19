import fs from 'node:fs';
function audit(rows){
 const groups=new Map();
 for(const r of rows){
   if(!r.stable_assignment.startsWith("4724DR-HI-USDA-FS-")||!/^(2023|2024)-/.test(r.obligated_date))throw Error("out of scope");
   if(!groups.has(r.stable_assignment))groups.set(r.stable_assignment,[]);
   groups.get(r.stable_assignment).push(r);
 }
 if(groups.size!==6||rows.length!==15)throw Error("unexpected roster");
 const cutoff=100000*100;
 const crossings=[];
 let down=0;
 for(const [id,g] of groups) {
   g.sort((a,b)=>a.amendment-b.amendment);
   g.reduce((balance,r,i)=>{
     if(r.amendment!==i||r.previous_ifmis_action!==(i?g[i-1].ifmis_action:null)||r.cumulative_cents!==balance+r.action_cents)throw Error("broken chain");
     return r.cumulative_cents;
   },0);
   const first=g[0],last=g.at(-1);
   if(first.cumulative_cents>=cutoff&&last.cumulative_cents<cutoff)down++;
   if(first.cumulative_cents<cutoff&&last.cumulative_cents>=cutoff){
     const cross=g.find(r=>r.cumulative_cents>=cutoff);
     crossings.push({id:id.slice(-5),amendment:cross.amendment,day:cross.obligated_date,balance_usd:cross.cumulative_cents/100,reason:"unknown in scoped review"});
   }
 }
 return {rows:rows.length,chains:groups.size,cutoff_usd:cutoff/100,crossings,down,within_same_cutoff_side:groups.size-crossings.length-down};
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
