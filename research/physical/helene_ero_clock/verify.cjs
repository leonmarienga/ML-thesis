// Independent attribute read via GDAL. Date arithmetic via UTC epoch.
const fs=require('node:fs');
const assert=require('node:assert/strict');
const attr=fs.readFileSync(process.argv[2],'utf8').trimEnd().split('\n');
const table=fs.readFileSync(process.argv[3],'utf8');
const report=JSON.parse(fs.readFileSync(process.argv[4],'utf8'));
const columns=attr.shift().split(',');
const gdal=table.split(/^OGRFeature\(.+?\):\d+\n/gm).slice(1).map(b=>{
  const rec=Object.fromEntries([...b.matchAll(/^  (\w+) \([^)]+\) = (.*?)\s*$/gm)].map(([,k,v])=>[k,v==='(null)'?'':v]));
  return columns.map(k=>{assert.ok(Object.hasOwn(rec,k));return rec[k]}).join(',');
});
assert.deepEqual(gdal,attr);
assert.equal(attr.length,report.dbf_attribute_rows);
const maps=attr.map(a=>Object.fromEntries(a.split(',').map((v,i)=>[columns[i],v])));
const key=x=>[Number(x.DAY),x.PRODISS,x.ISSUE,x.EXPIRE].join('/');
assert.equal(new Set(maps.map(key)).size,report.edition_window_tuples);
const kept=maps.filter(r=>r.EXPIRE==='202409271200');
assert.equal(new Set(kept.map(key)).size,report.rows.length);
const time=s=>Date.UTC(+s.slice(0,4),+s.slice(4,6)-1,+s.slice(6,8),+s.slice(8,10),+s.slice(10,12));
for(const r of report.rows){
  const keymatch=kept.filter(x=>key(x)===[r.day,r.prodiss,r.valid_start,r.valid_end].join('/'));
  assert.notEqual(keymatch.length,0);
  assert.deepEqual([...new Set(keymatch.map(x=>+x.CYCLE))].sort((a,b)=>a-b),r.cycle);
  assert.equal(r.exact,r.valid_start==='202409261200');
  assert.equal(r.overlap_minutes,(time(r.valid_end)-Math.max(time('202409261200'),time(r.valid_start)))/60000);
  assert.equal(r.lead_dam_minutes,(time('202409262154')-time(r.prodiss))/60000);
  assert.equal(r.lead_weather_minutes,(time('202409270739')-time(r.prodiss))/60000);
}
console.log(gdal.length+' independent attributes and '+report.rows.length+' matching clock rows.');
