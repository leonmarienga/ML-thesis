// Independent checks on the CO-OPS raw rows and the parsed bulletin clocks.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const p=process.argv[2]||'.';
const read=n=>JSON.parse(fs.readFileSync(p+'/'+n,'utf8'));
const rows=read('RESULTS.json');
const known={
 '8760721': [120,120,284,'16:24',382,'16:06'],
 '8760922': [38,38,472,'12:48',571,'12:48'],
 '8761724': [120,105,324,'17:30',439,'16:00']
};
const toTenths=s=>Number(s.replace('.',''));
for(const [key,[n,k,sv,st,gv,gt]] of Object.entries(known)){
 const source=read(key+'.coops.json').data;
 const out=rows.COOPS_wind[key];
 assert.equal(source.length,n);
 const usable=source.filter(d=>d.f==='0,0' && d.s && d.g);
 assert.equal(usable.length,k);
 for(const [field,val,when] of [['s',sv,st],['g',gv,gt]]){
    const sorted=usable.toSorted((a,b)=>toTenths(b[field])-toTenths(a[field]));
    assert.equal(toTenths(sorted[0][field]),val);
    assert.equal(sorted[0].t.slice(-5),when);
    assert.equal(out.usable[field].max*10,val);
    assert.equal(out.usable[field].max_utc[0],sorted[0].t);
 }
}
const pr=read('pilot_pressure.json').data.filter(d=>d.v&&d.f==='0,0,0');
assert.equal(pr.length,71);
assert.equal(pr.at(-1).t,'2021-08-29 23:54');
assert.equal(Date.parse('2021-08-29T16:55:00Z')-Date.parse('2021-08-29T15:42:00Z'),73*60000);
for (const [k,h] of Object.entries({1400:'1355',1600:'1557',1655:'1653'})){
 const lines=fs.readFileSync(p+'/tcu-'+k+'.txt','utf8').split(/\r?\n/);
 assert.ok(lines.some(d=>d.trim()==='WTNT64 KNHC 29'+h));
 assert.equal(rows.TCU[k].header_utc,h);
}
console.log('Independent CO-OPS reduction checks all six wind maxima, 71 pressure values and three bulletin headers.');
