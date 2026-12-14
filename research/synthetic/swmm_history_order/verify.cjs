const fs=require('node:fs'), path=require('node:path'), a=require('node:assert/strict');
const root=process.argv[2], result=JSON.parse(fs.readFileSync(process.argv[3]));
a.equal(result.runs.length,84);
const batches=new Map(),seen=new Set();
for(const row of result.runs) {
 const id=[row.setting,row.order.join('-'),row.probe,row.step].join('_');
 a.ok(!seen.has(id));seen.add(id);
 const inp=fs.readFileSync(path.join(root,id+'.inp'),'utf8');
 const records=[...inp.matchAll(/^STORM 01\/(\d\d)\/2000 (\d\d):(\d\d) (\d+)$/gm)];
 a.equal(records.length,625);
 let before=0,during=0;
 for(const [i,r] of records.entries()){
   const dt=(Number(r[1])-3)*1440+Number(r[2])*60+Number(r[3]), x=Number(r[4]);
   a.equal(dt,-2880+i*5);
   const begin=[-1230,-810,-450];
   const k=begin.findIndex(t=>dt>=t&&dt<t+30);
   const expected=k>=0?row.order[k]*2:dt>=0&&dt<30?36*row.probe:0;
   a.equal(x,expected);
   if(dt<0)before+=x;else during+=x;
 }
 a.equal(before,row.order.reduce((m,v)=>m+v,0)*12);a.equal(during,18*12*row.probe);
 const report=fs.readFileSync(path.join(root,id+'.rpt'),'utf8');
 const block=report.split('<<< Subcatchment S1 >>>')[1].split('<<<')[0];
 const p=block.split('\n').map(t=>t.trim().split(/\s+/))
    .filter(parts=>parts[0]==='01/03/2000'&&parts[1]>=result.times[0]&&parts[1]<=result.times[1]);
 a.equal(p.length,result.times[2]);
 const q=p.map(parts=>Number(parts.at(-1)));
 a.equal(Math.max(...q),row.peak_Lps);
 a.equal(q[0],row.first_Lps);a.equal(q.at(-1),row.last_Lps);
 const V=q.slice(1).reduce((m,x,i)=>m+(x+q[i])*0.03,0);
 a.ok(Math.abs(V-row.volume_m3)<0.000001,id);
 const key=row.setting+'|'+row.step;
 if(!batches.has(key))batches.set(key,[]);
 batches.get(key).push(row);
}
for(const s of result.summary){
 const rows=batches.get(s.setting+'|'+s.step);
 a.equal(rows.length,14);
 const nz=rows.filter(row=>row.order.some(x=>x>0));
 const probes=nz.filter(row=>row.probe===1).map(row=>row.peak_Lps);
 a.equal(probes.length,6);
 const m=Math.min(...probes),M=Math.max(...probes);
 a.deepEqual([m,M],s.peak_range_Lps);
 a.equal((M-m)/2,s.worst_case_point_lower_bound_Lps);
 a.equal(Math.max(...nz.filter(row=>row.probe===0).map(row=>row.peak_Lps)),s.no_probe_max_Lps);
 for(const t of [35,40,50])a.equal(probes.filter(x=>x>=t).length,s.count_reaching_threshold[t]);
}
console.log('84 independent input time-series and output checks passed.');
