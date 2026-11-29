import fs from "node:fs";
function matchedAudit(csv){
 const parse=s=>{let out=[],v="",q=false;for(let i=0;i<s.length;i++){const c=s[i];if(c==='"'){if(q&&s[i+1]==='"'){v+='"';i++;}else q=!q;}else if(c===","&&!q){out.push(v);v="";}else v+=c;}out.push(v);return out;};
 const lines=csv.trimEnd().split(/\r?\n/),header=parse(lines[0]); const data=lines.slice(1).map(s=>{const a=parse(s);if(a.length!==header.length)throw Error("CSV width");return Object.fromEntries(header.map((h,i)=>[h,a[i]]));}).filter(r=>r.incidentType!=="Biological").map(r=>({...r,id:+r.disasterNumber,fy:+r.fyDeclared,y:+r.target,band:+r.actual_band}));
 const cuts=[1e5,1e6,5e7,2e8,5e8]; const fixed=y=>cuts.filter(c=>y>=c).length;
 if(data.length!==912||new Set(data.map(r=>r.id)).size!==912||data.some(r=>r.y<0||!Number.isFinite(r.y)||r.band!==fixed(r.y)))throw Error("Cohort assertion");
 const avg=a=>a.reduce((x,y)=>x+y,0)/a.length;
 const quant=(a,q)=>{const b=[...a].sort((x,y)=>x-y);if(!b.length)throw Error("empty quantile");const i=(b.length-1)*q;return b[Math.floor(i)]*(1-i%1)+b[Math.ceil(i)]*(i%1);};
 const med=a=>quant(a,.5), logmean=a=>Math.expm1(avg(a.map(x=>Math.log1p(x))));
 const cat=["state","incidentType","declarationType","ihProgramDeclared","iaProgramDeclared","paProgramDeclared","hmProgramDeclared"];
 const num=["incident_month","declaration_delay_days"];
 const phys=["cyclone_max_wind_kt","cyclone_min_pressure_mb","cyclone_max_34kt_radius_nm","cyclone_landfall_records","mtbs_burned_acres","quake_magnitude","quake_depth_km","quake_shakemap_max_mmi","daymet_point_max_24h_mm","daymet_point_incident_total_mm","usgs_discharge_anomaly","measured_gust_kt","hail_in","tornado_ef","tornado_length_mi","tornado_width_yd"];
 const isnum=f=>num.includes(f)||phys.includes(f);
 const fields=[...cat,...num],views=[fields,["incidentType","declarationType","ihProgramDeclared","iaProgramDeclared","paProgramDeclared","hmProgramDeclared"],["state","incident_month","declaration_delay_days"]];
 function neighbors(train,test,fs){
  const ranges=fs.map(f=>{const v=train.filter(r=>r[f]!==""&&Number.isFinite(+r[f])).map(r=>+r[f]);return isnum(f)&&v.length?Math.max(quant(v,.9)-quant(v,.1),1):1;});
  return test.map(t=>train.map(r=>({r,d:fs.reduce((s,f,i)=>{const a=r[f],b=t[f];let d;if(isnum(f)){d=(a===""||b==="")?(a===b?0:1):Math.min(Math.abs(+a-+b)/ranges[i],1);}else d=+(a!==b);return s+d;},0)/fs.length})).sort((a,b)=>a.d-b.d||a.r.id-b.r.id).map(x=>x.r));
 }
 const prob=(rank,label)=>{let p=Array(6).fill(0);const ns=rank.slice(0,15);for(const r of ns)p[label(r.y)]++;return p.map(x=>x/ns.length);};
 const argmax=p=>p.indexOf(Math.max(...p));
 function experts(rank,train,label){
  const all=train.map(r=>r.y);return Array.from({length:6},(_,b)=>{
   const group=train.filter(r=>label(r.y)===b);if(!group.length)return 0; // absent group receives zero routing probability
   const n=rank.filter(r=>label(r.y)===b).slice(0,15);
   if(group.length<8||b>=3)return med(group.map(r=>r.y));
   if(b===0){const pos=n.filter(r=>r.y>0);return pos.length/n.length>=.5?logmean(pos.map(r=>r.y)):0;}
   return logmean(n.map(r=>r.y));
  });
 }
 const rows=[],folds=[];
 for(const screen of [false,true])for(let year=2019;year<=2024;year++){
  const test=data.filter(r=>r.fy===year);const latest=test.flatMap(r=>[r.start,r.declaration]).sort()[0];const held=new Set(test.map(r=>r.event_group));
  const train=data.filter(r=>r.fy<year&&(r.end||r.start)<latest&&!held.has(r.event_group)&&(!screen||r.declaration>="2012-10-01"));
  if(train.length<=40||train.some(r=>r.fy>=year||held.has(r.event_group)))throw Error("fold leakage");
  const positives=train.filter(r=>r.y>0).map(r=>r.y),qc=[.2,.4,.6,.8].map(q=>quant(positives,q));const qlabel=y=>y===0?0:1+qc.filter(c=>y>=c).length;
  const ranked=views.map(f=>neighbors(train,test,f)),physical=neighbors(train,test,[...fields,...phys]); 
  folds.push({screen,year,n_train:train.length,n_test:test.length,positive_quantile_cutpoints:qc,quantile_counts:Array.from({length:6},(_,i)=>train.filter(r=>qlabel(r.y)===i).length),fixed_counts:Array.from({length:6},(_,i)=>train.filter(r=>fixed(r.y)===i).length)});
  for(let i=0;i<test.length;i++){
   const t=test[i],rank=ranked[0][i],near=rank.slice(0,15),p=prob(rank,fixed),qm=prob(rank,qlabel),e=experts(rank,train,fixed),qe=experts(rank,train,qlabel),multi=p.map((x,j)=>avg(ranked.map(r=>prob(r[i],fixed)[j]))),ph=prob(physical[i],fixed),pe=experts(physical[i],train,fixed);
   const positive=near.filter(r=>r.y>0),posRank=rank.filter(r=>r.y>0).slice(0,15);
   const methods={
    single_log:logmean(near.map(r=>r.y)),
    marginal_median:med(train.map(r=>r.y)),
    hurdle:positive.length/near.length>=.5?logmean(posRank.map(r=>r.y)):0,
    fixed_hard:e[argmax(p)],fixed_soft:p.reduce((s,x,j)=>s+x*e[j],0),
    fixed_ensemble:e[argmax(multi)],fixed_oracle:e[t.band],
    quantile_hard:qe[argmax(qm)],quantile_soft:qm.reduce((s,x,j)=>s+x*qe[j],0),
    physical_hard:pe[argmax(ph)],physical_single_log:logmean(physical[i].slice(0,15).map(r=>r.y))
   };
   for(const [method,prediction] of Object.entries(methods)){
    if(!Number.isFinite(prediction)||prediction<0)throw Error("invalid prediction");
    const route=method==="fixed_hard"||method==="fixed_soft"?argmax(p):method==="fixed_ensemble"?argmax(multi):method==="physical_hard"?argmax(ph):method==="fixed_oracle"?t.band:null;
    rows.push({screen,fy:year,id:t.id,group:t.event_group,actual:t.y,band:t.band,method,prediction,route});
   }
  }
 }
 const metrics=[];
 for(const screen of [false,true])for(const method of [...new Set(rows.map(r=>r.method))]){
  const a=rows.filter(r=>r.screen===screen&&r.method===method);if(a.length!==376||new Set(a.map(r=>r.id)).size!==376)throw Error("held cohort mismatch");
  const ymean=avg(a.map(r=>r.actual)),err=a.map(r=>Math.abs(r.actual-r.prediction));const tail=a.filter(r=>r.band>=3);
  const recalls=Array.from({length:6},(_,i)=>{const s=a.filter(r=>r.band===i);return s.filter(r=>r.route===i).length/s.length;});
  metrics.push({screen,method,n:a.length,mae:avg(err),rmse:Math.sqrt(avg(err.map(x=>x*x))),medianAE:med(err),r2:1-err.reduce((s,x)=>s+x*x,0)/a.reduce((s,r)=>s+(r.actual-ymean)**2,0),logMAE:avg(a.map(r=>Math.abs(Math.log1p(r.actual)-Math.log1p(r.prediction)))),tail_n:tail.length,tailMAE:avg(tail.map(r=>Math.abs(r.actual-r.prediction))),route_accuracy:a[0].route===null?null:avg(a.map(r=>+(r.route===r.band))),route_recall:a[0].route===null?null:recalls});
 }
 const contrasts=[["fixed_hard","single_log"],["fixed_hard","hurdle"],["quantile_hard","fixed_hard"],["fixed_ensemble","fixed_hard"],["fixed_oracle","fixed_hard"],["fixed_soft","fixed_hard"],["physical_hard","fixed_hard"],["physical_single_log","single_log"]];
 let state=20261129;const random=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296;};
 const paired=[];
 for(const screen of [false,true])for(const [method,base] of contrasts){
  const a=rows.filter(r=>r.screen===screen&&r.method===method),b=new Map(rows.filter(r=>r.screen===screen&&r.method===base).map(r=>[r.id,r]));const groups=new Map();
  for(const r of a){const delta=Math.abs(r.prediction-r.actual)-Math.abs(b.get(r.id).prediction-r.actual);const v=groups.get(r.group)||[0,0];v[0]+=delta;v[1]++;groups.set(r.group,v);}
  const g=[...groups.values()],draw=[];for(let k=0;k<2000;k++){let s=0,n=0;for(let j=0;j<g.length;j++){const q=g[Math.floor(random()*g.length)];s+=q[0];n+=q[1];}draw.push(s/n);}
  paired.push({screen,method,base,delta_mae:g.reduce((s,x)=>s+x[0],0)/a.length,ci95:[quant(draw,.025),quant(draw,.975)],groups:g.length});
 }
 return {folds,metrics,paired,rows};
}
const input=process.argv[2]||"research/results/hazards/cohort_features.csv";
const output=process.argv[3]||"work/matched_ablation";
const result=matchedAudit(fs.readFileSync(input,"utf8"));
fs.mkdirSync(output,{recursive:true});
const {rows,...summary}=result;
fs.writeFileSync(output+"/summary.json",JSON.stringify(summary,null,2)+"\n");
fs.writeFileSync(output+"/predictions.csv",Object.keys(rows[0]).join(",")+"\n"+rows.map(r=>Object.values(r).join(",")).join("\n")+"\n");
