import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {execFileSync} from 'node:child_process';

const root=resolve(process.argv[2]);
const j=JSON.parse(readFileSync(process.argv[3],'utf8'));
assert.equal(j.length,4);
const decl=j.filter(e=>e.vector.includes('_DEL_')).sort((a,b)=>a.image_utc.localeCompare(b.image_utc));
const time=s=>Date.UTC(2022,6,+s.slice(0,2),+s.slice(14,16),+s.slice(17,19));
for(const [i,e] of decl.entries()){
 const filename=e.vector.split('_r1_')[0]+'_source_r1_v1.dbf';
 const ogr=execFileSync('ogrinfo',['-ro','-al','/vsizip/'+root+'/'+e.vector+'/'+filename],{encoding:'utf8'});
 const rows=ogr.split(/^OGRFeature/m).slice(1).map(s=>Object.fromEntries(
   Array.from(s.matchAll(/^  (\w+) \(\w+\) = (.*)$/gm),m=>m.slice(1))));
 assert.equal(rows.length,e.source_rows);
 assert.equal(rows.find(r=>r.src_id==='2').src_date,'12/07/2021');
 const features=execFileSync('ogrinfo',['-ro','-al','-geom=NO','/vsizip/'+root+'/'+e.vector+'/'+filename.replace('_source_','_observedEventA_').replace('.dbf','.shp')],{encoding:'utf8'});
 const wanted=features.match(/dmg_src_id \(\w+\) = (\d+)/)[1];
 assert.equal(wanted,e.event_source_id);
 const linked=rows.find(r=>r.src_id===wanted);
 assert.equal(!!linked,i!==1);
 if(linked) assert.deepEqual(linked,e.source_post_match);
 const area=Number(features.match(/^  area \(Real\) = ([0-9.]+)/m)[1]);
 assert.ok(Math.abs(area-e.vector_attribute_area_ha)<1e-6);
 const raw=execFileSync('pdftotext',['-raw',root+'/'+e.pdf,'-'],{encoding:'utf8'});
 assert.equal(Number(raw.match(/^Burnt area ha ([0-9 .]+)/m)[1].trim().replaceAll(' ','')),e.map_area_ha);
}
assert.deepEqual(decl.slice(1).map((e,i)=>(time(e.image_utc)-time(decl[i].image_utc))/60000),[1405,2865]);
assert.equal((time(decl[2].image_utc)-time(decl[0].image_utc))/60000,4270);
console.log('GDAL checked 17 DBF source rows, 3 independently read vector attributes and references; 2 adjacent and 1 nonadjacent clocks checked.');
