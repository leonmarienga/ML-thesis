import assert from 'node:assert/strict';
import fs from 'node:fs';
const [dir,file]=process.argv.slice(2), data=JSON.parse(fs.readFileSync(file,'utf8'));
const shapes={V:[0,0,1,3,1,0,1,0,2,3,1,0],W:[2,0,0,0,1,1,1,1,0,0,2,4],X:[0,4,0,2,0,0,0,2,0,4,0,0]};
const geo={F:[45,.35,.024],G:[190,1.8,.014]},keys=['peak_lps','stored_m3','out_m3'];
const sum=x=>x.reduce((a,b)=>a+b,0),check=(x,y,t=1e-8)=>assert(Math.abs(x-y)<=t,JSON.stringify([x,y,t]));
const cases=Object.keys(shapes).flatMap(h=>Object.keys(geo).flatMap(g=>[18,26,34].map(d=>h+'-'+g+'-'+d)));
assert.deepEqual(data.rows.map(r=>r.case),cases);assert.equal(data.case_count,18);
function nonlinear(rain,[w,s,n]){
 const alpha=w/10000*Math.sqrt(s/100)/n;
 const rate=h=>alpha*h**(5/3);
 let h=0,best=0,release=0;
 // Independent explicit midpoint, with all dry intervals integrated in one analytic step.
 for(const v of [...rain,0]){
  if(v===0){
   const next=h/(1+(2/3)*alpha*Math.pow(h,2/3)*300)**(3/2);
   release+=(h-next)*10000;h=next;continue;
  }
  for(let j=0;j<600;j++){
   const input=v/3600000, half=h+.25*(input-rate(h)),drain=rate(half);
   release+=.5*drain*10000;h+=.5*(input-drain);
   assert(h>=0 && drain>=0);
   best=Math.max(best,rate(h)*1e7);
  }
 }
 const after=h/(1+(2/3)*alpha*Math.pow(h,2/3)*10500)**(3/2);
 release+=(h-after)*10000;
 return [best,after*10000,release];
}
function linear(rain,[w,s,n],scaled){
 const tau=scaled?4/Math.pow(w/100*Math.sqrt(s)*.015/n,.6):4;
 const q=i=>10000/3600*(1-Math.exp(-5/tau))*sum(rain.slice(0,i+1).map((v,j)=>v*Math.exp(-5*(i-j)/tau)));
 const store=q(47)*60*tau/1000;
 return [Math.max(...rain.map((_,i)=>q(i))),store,10*sum(rain)/12-store];
}
for(const r of data.rows){
 const [shape,g,d]=r.case.split('-');
 const rain=shapes[shape].map(w=>w*Number(d));assert.deepEqual(r.rain_mm_h,rain);
 const [w,s,n]=geo[g];
 const inp=fs.readFileSync(dir+'/'+r.case+'.inp','ascii');
 const source=inp.split('[TIMESERIES]')[1].split('[REPORT]')[0].trim().split('\n').map(line=>line.split(/ +/));
 assert.deepEqual(source.map(row=>Number(row.at(-1))),[...rain,0]);
 assert(inp.includes('S1 RG J1 1.0 100.0 '+w+' '+s+' 0')&&inp.includes('S1 '+n+' 0.150'));
 const raw=fs.readFileSync(dir+'/'+r.case+'.rpt','latin1');
 const block=raw.split('Runoff Quantity Continuity')[1].split('Flow Routing Continuity')[0];
 const last=label=>Number(block.split('\n').find(x=>x.trim().startsWith(label)).trim().split(/ +/).at(-1));
 const peak=raw.match(/Subcatchment Runoff Summary[\s\S]*?^\s*S1\s+(.*)$/m)[1].trim().split(/\s+/).map(Number)[8];
 check(peak,r.swmm.peak_lps);check(10*last('Surface Runoff'),r.swmm.out_m3);check(10*last('Final Storage'),r.swmm.stored_m3);
 assert(Math.abs(last('Continuity Error (%)'))<=1);
 for(const [arm,pred] of Object.entries({shared:linear(rain,geo[g],false),scaled:linear(rain,geo[g],true),nonlinear:nonlinear(rain,geo[g])})){
  keys.forEach((key,i)=>check(pred[i],r.model[arm][key],arm==='nonlinear'?(i===0?.2:.01):1e-8));
  check(r.model[arm].stored_m3+r.model[arm].out_m3,Number(d)*10);
 }
}
for(const [g,v] of Object.entries(data.errors)){
 const rows=data.rows.filter(r=>g==='all'||r.geometry===g);
 for(const [arm,x] of Object.entries(v))for(const [metric,v] of Object.entries(x)){
  const e=rows.map(r=>Math.abs(r.model[arm][metric]-r.swmm[metric]));
  check(sum(e)/rows.length,v.mae);check(Math.max(...e),v.max);
 }
}
console.log('18 exact design/report pairs, 162 independent model outputs, mass closure and all stratum metrics checked.');
