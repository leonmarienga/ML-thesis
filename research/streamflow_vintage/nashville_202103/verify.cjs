/* Independent check of actual stage crossings and the exact two eligible products. */
const {readFileSync}=require("node:fs");
const {gunzipSync}=require("node:zlib");
const {execFileSync}=require("node:child_process");
const {createHash}=require("node:crypto");
const a=require("node:assert/strict");
const parsed=JSON.parse(readFileSync("RESULTS.json"));
const d=JSON.parse(gunzipSync(readFileSync("USGS.json.gz")));
const vals=d.features.map(f=>{
 const r=f.properties;
 a.equal([r.monitoring_location_id,r.parameter_code,r.unit_of_measure,r.approval_status,r.qualifier].join("|"),"USGS-03431500|00065|ft|Approved|");
 return [Date.parse(r.time),Math.round(Number(r.value)*100)];
}).sort((x,y)=>x[0]-y[0]);
a.equal(vals.length,241);
a.ok(vals.every((x,i)=>x[0]===Date.UTC(2021,2,27)+i*1800000));
const hit=[];
for(let i=0;i<vals.length;i++) if(vals[i][1]>=4000) hit.push(i);
a.equal(hit.length,77);
a.equal(hit.at(-1)-hit[0],76);
const lo=vals[hit[0]-1],hi=vals[hit[0]],outLo=vals[hit.at(-1)],outHi=vals[hit.at(-1)+1];
const peak=vals.reduce((best,c)=>c[1]>best[1]?c:best);
for(const [k,v] of [["entry",[lo,hi]],["exit",[outLo,outHi]],["sampled_peak",[peak]]]){
 const w=k==="sampled_peak"?[parsed[k]]:parsed[k];
 a.deepEqual(w.map(x=>[Date.parse(x[0]),Math.round(Number(x[1])*100)]),v);
}
const products=[
 ["FLWOHX_202103280825_77c55cf0dad2.txt","280825","210328T1541Z","210329T1200Z","210330T2151Z",Date.UTC(2021,2,28,8,25)],
 ["FLSOHX_202103281540_42730c5d1857.txt","281540","210328T1848Z","210329T0600Z","210330T2151Z",Date.UTC(2021,2,28,15,40)]
];
const archived=execFileSync("unzip",["-Z1","NAST1-members.zip"],{encoding:"utf8"}).trim().split("\n");
a.equal(archived.length,12);
const tied=archived.filter(s=>s.startsWith("FLSOHX_202103302117"));
a.equal(tied.length,2);
for(const action of ["NEW","CAN"]){
 a.ok(tied.some(f=>execFileSync("unzip",["-p","NAST1-members.zip",f],{encoding:"utf8"}).split("$$").some(s=>s.includes("/NAST1.")&&s.includes("/O."+action+".KOHX.FL."))));
}
a.equal(parsed.comparisons.length,2);
const utc=k=>Date.UTC(2000+Number(k.slice(0,2)),Number(k.slice(2,4))-1,Number(k.slice(4,6)),Number(k.slice(7,9)),Number(k.slice(9,11)));
for(let i=0;i<products.length;i++){
 const [name,stamp,begin,crest,end,issue]=products[i];
 const p=parsed.comparisons[i];
 const b=execFileSync("unzip",["-p","NAST1-members.zip",name]);
 const text=b.toString();
 a.ok(text.match(new RegExp("WGUS[0-9]{2} KOHX "+stamp)));
 const exact=text.split("$$").find(x=>x.includes("/NAST1.1.ER."+begin+"."+crest+"."+end+".NO/"));
 a.ok(exact&&exact.includes("Flood stage is 40.0 feet")&&exact.includes("crest of 41.9 feet"));
 a.equal(p.sha256,createHash("sha256").update(b).digest("hex"));
 const m=(x,y)=>(x-y)/60000;
 a.deepEqual(p.forecast_begin_minus_observed_bracket_min,[m(utc(begin),hi[0]),m(utc(begin),lo[0])]);
 a.deepEqual(p.forecast_end_minus_observed_bracket_min,[m(utc(end),outHi[0]),m(utc(end),outLo[0])]);
 a.deepEqual(p.authored_to_first_transition_bounds_min,[m(lo[0],issue),m(hi[0],issue)]);
 a.equal(p.forecast_crest_minus_sampled_peak_min,m(utc(crest),peak[0]));
 a.equal(p.forecast_crest_minus_sampled_peak_ft,(4190-peak[1])/100+"");
}
console.log("PASS: 241 stage samples, two 30-minute transition brackets, unique sampled peak, two authored comparisons and same-minute advisory/cancellation verified independently.");
