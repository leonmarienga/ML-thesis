import assert from 'node:assert/strict';
import fs from 'node:fs';
const [dir,f]=process.argv.slice(2);
const a=JSON.parse(fs.readFileSync(f,'utf8')),R=a.rows;
const sum=v=>v.reduce((a,b)=>a+b,0), k=10000/3600;
const close=(p,q)=>assert(Math.abs(p-q)<1e-8,JSON.stringify([p,q]));
const g={A:[65,.5,.018],B:[100,1,.015],C:[145,1.5,.016],D:[35,.25,.025],E:[230,2,.013]};
const shapes={U:[1,1,1,1,1,1,1,1,1,1,1,1],M:[1,1,1,1,2,2,2,2,0,0,0,0],R:[0,0,0,0,1,1,1,1,2,2,2,2],P:[0,0,0,4,4,4,0,0,0,0,0,0],S:[3,3,0,0,0,0,2,2,2,0,0,0],T:[0,2,2,0,0,0,0,2,2,2,2,0]};
const spec=[['train','UMRP','ABC',[16,24,32,40]],['shape','ST','ABC',[20,28,36]],
['geometry_depth','UMRP','DE',[20,28,36]],['joint','ST','DE',[20,28,36]]];
const id=r=>[r.split,r.shape,r.geometry,r.depth_mm].join('-');
const required=spec.flatMap(([sp,sh,ge,de])=>[...sh].flatMap(h=>[...ge].flatMap(g=>de.map(d=>[sp,h,g,d].join('-')))));
assert.deepEqual(R.map(id),required);
const train=R.filter(r=>r.split==='train'), test=R.filter(r=>r.split!=='train');
const trainingForcings=new Set(train.map(r=>JSON.stringify(r.rain_mm_h)));
assert(test.every(r=>!trainingForcings.has(JSON.stringify(r.rain_mm_h))));
function memory(r,tau,scaled){
 const [w,s,n]=g[r.geometry],adj=scaled?tau/(w/100*Math.sqrt(s)*.015/n)**.6:tau;
 // Direct finite convolution, independently of the recurrence used in Python.
 const p=j=>k*(-Math.expm1(-5/adj))*sum(r.rain_mm_h.slice(0,j+1).map((v,index)=>v*Math.exp(-5*(j-index)/adj)));
 const stored=60*adj*p(47)/1000;
 return [Math.max(...r.rain_mm_h.map((_,i)=>p(i))),10*r.depth_mm-stored,stored];
}
const tauGrid=[.5,1,2,3,4,5,7.5,10,15,20,30];assert.deepEqual(a.parameters.tau_grid_min,tauGrid);
const peak=r=>k*Math.max(...r.rain_mm_h);
const gain=sum(train.map(r=>peak(r)*r.target_peak_lps))/sum(train.map(r=>peak(r)**2));
close(gain,a.parameters.peak_multiplier);
const selected={};
for(const arm of ['shared','scaled']){
 const loss=tauGrid.map(t=>sum(train.map(r=>Math.abs(memory(r,t,arm==='scaled')[0]-r.target_peak_lps)))/train.length);
 loss.forEach((v,i)=>close(v,a.parameters.train_mae_grid[arm][i]));
 selected[arm]=tauGrid[loss.indexOf(Math.min(...loss))];
 assert.equal(selected[arm],a.parameters.selected_tau_min[arm]);
}
let scalarChecks=0;
for(const r of R){
 const key=id(r);
 assert.deepEqual(r.rain_mm_h,shapes[r.shape].map(w=>w*r.depth_mm));
 const text=fs.readFileSync(dir+'/'+key+'.inp','ascii');
 const inputs=text.split('[TIMESERIES]')[1].split('[REPORT]')[0].trim().split('\n').map(x=>x.trim().split(/ +/));
 assert.deepEqual(inputs.map(q=>Number(q[3])),[...r.rain_mm_h,0]);
 const [w,s,n]=g[r.geometry];
 assert(text.includes('S1 RG J1 1.0 100.0 '+w+' '+s+' 0')&&text.includes('S1 '+n+' 0.150'));
 const raw=fs.readFileSync(dir+'/'+key+'.rpt','latin1');
 const cells=raw.match(/Subcatchment Runoff Summary[\s\S]*?^\s*S1\s+(.*)$/m)[1].trim().split(/\s+/).map(Number);
 assert.equal(cells[0],r.depth_mm);assert.equal(cells[6],r.target_runoff_mm);assert.equal(cells[8],r.target_peak_lps);
 const block=raw.split('Runoff Quantity Continuity')[1].split('Flow Routing Continuity')[0];
 const last=label=>Number(block.split('\n').find(x=>x.trim().startsWith(label)).trim().split(/ +/).at(-1));
 close(10*last('Surface Runoff'),r.swmm_surface_runoff_m3);
 close(10*last('Final Storage'),r.swmm_end_storage_m3);
 assert(Math.abs(r.runoff_error_percent)<=1);
 assert(Math.abs(10*r.depth_mm-r.swmm_surface_runoff_m3-r.swmm_end_storage_m3)<=.03+1e-9+10*r.depth_mm*Math.abs(r.runoff_error_percent)/100);
 const shared=memory(r,selected.shared,false),scaled=memory(r,selected.scaled,true);
 const pred={rain_mean:k*r.depth_mm,rain_max:peak(r),calibrated_max:gain*peak(r),shared:shared[0],scaled:scaled[0]};
 for(const [j,n] of Object.entries(pred))close(n,r.pred_lps[j]);
 [r.memory_volume_m3.shared_out,r.memory_volume_m3.shared_end_storage,r.memory_volume_m3.scaled_out,r.memory_volume_m3.scaled_end_storage]
 .forEach((v,i)=>close(v,[shared[1],shared[2],scaled[1],scaled[2]][i]));
 scalarChecks+=9;
}
function metrics(rows,target){
 for(const [arm,stats] of Object.entries(target)){
  const e=rows.map(r=>Math.abs(r.pred_lps[arm]-r.target_peak_lps));
  close(sum(e)/rows.length,stats.mae_lps);close(Math.max(...e),stats.max_abs_error_lps);
 }
}
for(const [split,data] of Object.entries(a.metrics))metrics(R.filter(r=>r.split===split),data);
for(const [geom,data] of Object.entries(a.joint_by_geometry))metrics(R.filter(r=>r.split==='joint'&&r.geometry===geom),data);
console.log('Verified '+R.length+' exact INP/RPT cases, '+scalarChecks+' independent prediction/volume calculations, training choices, six error tables and split exclusions.');
