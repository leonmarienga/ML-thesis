const fs=require('node:fs'), zlib=require('node:zlib');
const j=(f)=>JSON.parse(zlib.gunzipSync(fs.readFileSync(f)));
const s=j('pilot-00065.json.gz').features.map(x=>x.properties);
const e=j('pilot-63160.json.gz').features.map(x=>x.properties);
const h=j(process.argv[2]).station_rows.filter(x=>x.code==='HGIRG');
const off=(a,b)=>Math.round(a*100)-Math.round(b*100);
let counts={};
for(const row of s){
 const ev=e.find(x=>x.time===row.time), hv=h.find(x=>x.observation_utc===row.time);
 const v=[off(ev.value,row.value),off(hv.line.split(' ').at(-1),row.value)].join(',');
 counts[v]=(counts[v]||0)+1;
}
if(JSON.stringify(counts)!=='{"19133,7":18}')throw Error(JSON.stringify(counts));
console.log(JSON.stringify(counts));
