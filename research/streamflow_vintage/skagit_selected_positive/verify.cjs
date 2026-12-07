'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const path=process.argv[2];
const rows=fs.readFileSync(path,'ascii').trimEnd().split('\n');
assert.equal(rows.shift(),'archive\tentity\tstart_utc\tend_utc\tinterval');
assert.equal(rows.length,30);
const kinds=[['IEM','FLWSEW/KSEW','[start,end)'],['IEM','FLSSEW/KSEW','[start,end)'],['USGS','USGS-12200500/00065/00011','[start,end]']];
const dt=(d)=>'2021-11-'+d+'T00:00:00Z';
for(const [i,row] of rows.entries()){
  const [a,e,l]=kinds[i%3], d=11+Math.floor(i/3);
  assert.equal(row,[a,e,dt(d),dt(d+1),l].join('\t'));
}
const grid=(a,b)=>((Date.parse(dt(b))-Date.parse(dt(a)))/1800000);
assert.equal(grid(13,19),288);
assert.equal(grid(11,21),480);
console.log(JSON.stringify({partitions:30,warning_partitions:20,stage_partitions:10,warning_product_hours:480,main_half_hours:288,padded_half_hours:480,network_reads:0,verified:true}));
