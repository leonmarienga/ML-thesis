const fs = require('fs'), z = require('zlib'), a = require('assert/strict'), path = require('path');
const p = process.argv[2];
const read = file => fs.readFileSync(file);
const dec = file => z.gunzipSync(read(file)).toString();
const obs = file => JSON.parse(dec(file)).features.map(x => x.properties).map(x => [Date.parse(x.time), Math.round(Number(x.value)*100)]);
const table = file => file.trim().split('\n').slice(1).map(x => x.split(','));
const observed = obs('usgs.json.gz');
const f = table(dec(path.join(p,'values.csv.gz')));
const c = JSON.parse(read(path.join(p,'receipt.json'))).records;
const L = table(read('timings.csv').toString());
a.equal(L.length, 20);
a.equal(new Set(L.map(r => [r[0],r[2],r[3]].join())).size, 20);
function valueAt(source, t) {
  const matched=source.filter(x => x[0] === t);
  a.equal(matched.length, 1);
  return matched[0][1];
}
for(const [id,head,hor,q,...cells] of L) {
  a.ok([6,12].includes(+hor) && [16,18].includes(+q));
  const expected = c.find(x => x.bulletin_display_utc.slice(0,16).replace(/[-T:]/g,'') === id);
  a.equal(head,expected.wmo_heading_utc);
  const start = Date.parse(head), end = start + Number(hor)*3600000;
  const series = f.filter(x => x[0] === id).map(x => [Date.parse(x[1]), Math.round(Number(x[2])*100)]);
  for(const [pos,step,input] of [[0,60,series],[8,15,observed]]) {
    const span = step*60000, sample=[];
    for(let t = (Math.floor(start/span)+1)*span; t <= end; t += span) sample.push(valueAt(input,t));
    a.equal(sample.length, Number(cells[pos]));
    a.equal(Math.max(...sample), Math.round(Number(cells[pos+7])*100));
    a.ok(sample.every(v => v < Number(q)*100));
    a.deepEqual(cells.slice(pos+1,pos+7), ['below','','','','','']);
  }
}
const pos = obs('control.json.gz');
a.equal(pos.length,145);
a.equal(new Set(pos.map(x => x[0])).size,145);
const loc = Object.fromEntries(pos), first=Date.parse('2023-01-09T00:00:00Z');
const heights = Array.from({length:145},(_,i) => loc[first+i*900000]);
a.ok(heights.every(Number.isInteger));
const peak = Math.max(...heights), j=heights.findIndex(v => v >=1600);
const iso = t => new Date(t).toISOString().replace('.000Z','+00:00');
a.ok(j>0 && peak<1800);
const t = 'n=145 peak_ft='+String(peak/100)+'\n16 ft: '+iso(first+(j-1)*900000)+' '+heights[j-1]/100+' ft -> '+iso(first+j*900000)+' '+heights[j]/100+' ft\n18 ft: no sampled exceedance\n';
a.equal(t,read('control.txt').toString());
console.log('Independent integer-cent and absolute-cadence replay matched all 20 paired rows and the 145-point positive control.');
