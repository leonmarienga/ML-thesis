import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {execFileSync} from 'node:child_process';
const d=resolve(process.argv[2]), j=JSON.parse(readFileSync(process.argv[3],'utf8'));
const catalog=JSON.parse(readFileSync(d+'/rhodes-api.json','utf8'));
const p=catalog.results[0].aois[0].products.filter(e=>e.type==='DEL').sort((a,b)=>a.monitoringNumber-b.monitoringNumber);
const ms=s=>Date.parse(s+'Z');
const minutes=(a,b)=>(ms(b)-ms(a))/60000;
assert.deepEqual(p.slice(0,-1).map((e,k)=>minutes(e.images[0].acquisitionTime,p[k+1].images[0].acquisitionTime)),[1487,1428,1431,1422,1434,1416,1487,1425]);
assert.deepEqual(p.slice(0,-1).map((e,k)=>minutes(e.version.deliveryTime,p[k+1].images[0].acquisitionTime)),[-2908,-1477,906,908,875,887,980,1051]);
assert.ok(p.slice(0,-1).every((e,k)=>minutes(e.expectedDelivery,p[k+1].images[0].acquisitionTime)>0));
assert.ok(p.every(e=>p.every(f=>Math.abs(minutes(e.version.deliveryTime,f.images[0].acquisitionTime)-1440)>60)));
for(const [n,e] of p.entries()){
    const pth=d+'/archives/'+n+'.zip';
    const files=execFileSync('unzip',['-Z1',pth],{encoding:'utf8'}).trim().split('\n');
    const rows=(find)=>execFileSync('ogrinfo',['-ro','-al','-geom=NO','/vsizip/'+pth+'/'+files.find(find)],{encoding:'utf8'}).split(/^OGRFeature/m).slice(1)
       .map(s=>Object.fromEntries(Array.from(s.matchAll(/^  (\w+) \(\w+\) = (.*)$/gm),m=>m.slice(1))));
    const sources=rows(k=>/_source_.*\.dbf$/.test(k));
    const events=rows(k=>/_observedEventA_.*\.shp$/.test(k));
    const area=events.reduce((s,r)=>s+Number(r.area),0);
    assert.equal(events.length,j.records[n].features);
    assert.ok(Math.abs(area-j.records[n].vector_ha)<1e-6);
    for(const r of events){
      const s=sources.find(x=>x.src_id===r.dmg_src_id);
      assert.equal(s.eventphase,'Post-event');
      const [d,m,y]=s.src_date.split('/');
      assert.equal(y+'-'+m+'-'+d+s.source_tm.slice(0,-1),e.images[0].acquisitionTime);
    }
}
console.log('Independent GDAL shapefile/DBF check: 9 products, 27 polygon features, 9 post-event joins. Clock check: 8 acquisition matches; 2 impossible using archived editions; zero 24h matches from version delivery.');
