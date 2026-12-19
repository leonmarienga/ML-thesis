function evaluate() {
 const band=x=>Math.max(0,Math.min(6,Math.floor(x/3)));
 const table={short:Array.from({length:7},()=>[0,0,0]),long:Array.from({length:7},()=>[0,0,0])};
 const steps={short:[-1,1],long:[-3,3]};
 for(const [name,offsets] of Object.entries(steps))
 for(let fixed=0;fixed<=20;fixed++)
 for(const error of offsets){
   const initial=band(fixed+error), mature=band(fixed);
   table[name][initial][Math.sign(mature-initial)+1]++;
 }
 // Independent inversion: count latent scores implied by each possible raw initial reading.
 for(const [name,offsets] of Object.entries(steps)){
   const inv=Array.from({length:7},()=>[0,0,0]);
   for(let obs=-3;obs<=23;obs++)for(const offset of offsets){
     const implied=obs-offset;
     if(implied<0 || implied>20)continue;
     const a=band(obs),b=band(implied);
     inv[a][b<a?0:b===a?1:2]++;
   }
   if(JSON.stringify(inv)!==JSON.stringify(table[name]))throw Error("inverted counts disagree");
 }
 const summary=Object.fromEntries(Object.entries(table).map(([name,rows])=>[name,rows.reduce(([d,s,u],[a,b,c])=>[d+a,s+b,u+c],[0,0,0])]));
 if(Object.values(summary).some(a=>a.reduce((x,y)=>x+y,0)!==42||a[0]!==a[2]))throw Error("symmetry check");
 return {directions:["down","same","up"],initial_band_rows:table,totals:summary,real_scope_changes:0};
}
console.log(JSON.stringify(evaluate(),null,2));
