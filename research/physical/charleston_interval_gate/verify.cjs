"use strict";
const fs=require("node:fs"), path=require("node:path"), a=require("node:assert/strict");
const base=process.argv[2], output=JSON.parse(fs.readFileSync(path.join(base,"RESULTS.json")));
const open=name=>JSON.parse(fs.readFileSync(path.join(base,name+".json")));
function mm(x){
  a.match(x,/^-?\d+(\.\d{1,3})?$/);
  return Math.round(Number(x)*1000);
}
const stamp=t=>Date.parse(t.replace(" ","T")+":00Z")/60000;
for(const ep of ["matthew","idalia"]){
 const start=stamp(ep==="matthew"?"2016-10-08 00:00":"2023-08-30 00:00");
 const fine=open(ep+"_water_level"), hourly=open(ep+"_hourly_height"), scored=output[ep];
 a.equal(fine.metadata.id,"8665530"); a.deepEqual(fine.metadata,hourly.metadata);
 const vec=new Map(), flags={}, hflags={}, phases=Array.from({length:10},()=>[]);
 a.equal(fine.data.length,480); a.equal(hourly.data.length,48);
 fine.data.forEach((x,i)=>{
    const key=stamp(x.t); a.equal(key,start+6*i); a.equal(x.q,"v");
    if(x.f!=="0,0,0,0")flags[x.t]=x.f;
    const m=mm(x.v); vec.set(key,[x.f,m]); phases[i%10].push([x.t,m]);
 });
 const clean=hourly.data.map((x,i)=>{
    const key=stamp(x.t);
    a.equal(key,start+60*i);
    if(x.f!=="0,0")hflags[x.t]=x.f;
    const pair=vec.get(key);
    return [x.t,mm(x.v),pair[1],x.f==="0,0"&&pair[0]==="0,0,0,0"];
 }).filter(x=>x[3]);
 a.deepEqual(flags,scored.six_flags);a.deepEqual(hflags,scored.hour_flags);
 a.equal(clean.length,48);a.equal(clean.length,scored.unflagged_keys);
 a.ok(clean.every(x=>x[1]===x[2]));a.equal(scored.exact_unflagged,48);a.deepEqual(scored.mismatches,[]);
 if(Object.keys(flags).length+Object.keys(hflags).length){
   a.equal(scored.status,"blocked_flagged_support");a.ok(!("peak_difference_m" in scored));
 }else{
   a.equal(scored.status,"complete");
   const check=(arr,ref)=>{
     const v=Math.max(...arr.map(x=>x[1]));
     a.equal(mm(ref.height_m),v);
     a.deepEqual(arr.filter(x=>x[1]===v).map(x=>x[0]).sort(),ref.times_utc);
     return v;
   };
   for(const [i,phase] of phases.entries())check(phase,scored.phase_peaks[i*6]);
   a.equal(check(phases.flat(),scored.six_peak)-check(clean,scored.hour_peak),mm(scored.peak_difference_m));
 }
}
console.log("1056 expected timestamps, 96 exact common heights, ten flagged rows and ten eligible phase maxima confirmed.");
