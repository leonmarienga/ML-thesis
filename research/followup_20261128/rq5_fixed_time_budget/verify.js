const fs=require('node:fs'),a=require('node:assert/strict');
const got=JSON.parse(fs.readFileSync('results.json'));
const S=[[6,8,9],[7,4,9],[7,6,8]];
const choices=['human','ai','wait1','wait4'];
const want={};let rows=0;
function clock(order,mask,stop,cap,human){
 let now=0,score=0,finals=0,assisted=0;
 for(const idx of order){
   const ready=now+(cap===0&&!human?1:2);
   if(ready>stop)break;
   if(cap===0){now=ready;score+=S[idx][human?0:1];}
   else {
     const D=(mask>>idx)&1?4:1;
     const revised=D<=cap?ready+D+1:Infinity;
     const deadline=ready+cap;
     if(revised<=stop){now=revised;score+=S[idx][2];assisted++;}
     else {now=Math.min(stop,deadline,ready+D+1);score+=S[idx][0];}
   }
   finals++;
 }
 return [score,finals,assisted];
}
for(const b of [4,6,8,10,12]){
 let stats={};for(const p of choices)stats[p]={total:0,finals:0,assisted:0,vs_human:[0,0,0]};
 for(let x=0;x<3;x++)for(let y=0;y<3;y++)if(x!==y)for(let m=0;m<8;m++){
   const order=[x,y,3-x-y],base=clock(order,m,b,0,true)[0];rows++;
   [0,0,1,4].forEach((cap,i)=>{const [s,f,j]=clock(order,m,b,cap,i===0),v=stats[choices[i]];
     v.total+=s;v.finals+=f;v.assisted+=j;v.vs_human[Math.sign(s-base)+1]++;
   });
 }
 want[b]=stats;
}
a.deepEqual(got,{rows,budget_results:want});console.log('PASS: independent absolute-time schedule reconstruction');
