const fs=require('node:fs');
function verify(fixtures){
const rows=[];
for(const {name,k,d,counts} of fixtures){
const contrasts=counts.flatMap((n,i)=>Array(n).fill(i-1));
const lim=Array.from({length:contrasts.length+1},()=>[Infinity,-Infinity]);
for(let mask=0;mask<(1<<contrasts.length);mask++){let total=0,m=0;for(const [i,c] of contrasts.entries())if(mask&(1<<i)){m++;total+=c;}lim[m][0]=Math.min(lim[m][0],d+total);lim[m][1]=Math.max(lim[m][1],d+total);}
for(let m=0;m<=contrasts.length;m++){
let lo=d,hi=d;for(let i=0;i<m;i++){lo+=contrasts[i];hi+=contrasts[contrasts.length-i-1];}
if(lo!==lim[m][0]||hi!==lim[m][1])throw Error(name);
rows.push({name,m,denominator:k+m,lower:lo,upper:hi});
}}
return rows;
}
const read=x=>JSON.parse(fs.readFileSync(x,'utf8'));
require('node:assert/strict').deepEqual(verify(read('fixtures.json')),read('results.json'));
