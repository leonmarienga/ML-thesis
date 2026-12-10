import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
const root=process.argv[2];
const fail=(test,msg)=>{if (!test) throw new Error(msg)};
function loadTSV(file) {
  const [header,...lines]=readFileSync(file,'utf8').trimEnd().split('\n').map(s=>s.split('\t'));
  return lines.map(r=>Object.fromEntries(header.map((k,i)=>[k,r[i]])));
}
const docs=new Map(loadTSV('MANIFEST.tsv').map(r=>{
  const b=readFileSync(join(root,r.filename));
  fail(b.length===Number(r.bytes)&&createHash('sha256').update(b).digest('hex')===r.sha256,r.filename);
  return [r.filename,{body:JSON.parse(b),url:r.url}];
}));
const sum=a=>a.reduce((a,b)=>a+b,0);
const rows=loadTSV('LEDGER.tsv');
fail(rows.length===15&&new Set(rows.map(r=>r.event+'/'+r.role)).size===15,'row count');
for (const r of rows) {
  const p=docs.get(r.event+'.json').body.properties;
  const products=p.products.losspager;
  const t=Number(r.edition_ms);
  const origin=Number(r.origin_ms);
  const all=products.map(x=>x.updateTime);
  const prod=products.find(x=>x.updateTime===t);
  fail(origin===p.time&&prod&&prod.source==='us'&&prod.code===r.event,r.event);
  fail(Number(r.archive_editions)===all.length&&Number(r.within_15min)===all.filter(v=>v<=origin+900000).length,'support');
  fail((prod.properties.release??'')===r.released_flag && (prod.properties.alertlevel??'')===r.encoded_alert,'release/alert');
  const cut=r.role==='at_60min'?3600000:r.role==='at_24h'?86400000:null;
  const ok=cut!==null?t===Math.max(...all.filter(v=>v<=origin+cut)):
    r.role==='first_archived'?t===Math.min(...all):
    r.role==='marked_release'?prod.properties.release==='true':
    r.role==='latest_archive'&&t===Math.max(...all);
  fail(ok, r.role);
  const doc=docs.get(r.event+'-'+t+'.json');
  fail(doc.url===prod.contents['json/exposures.json'].url,'asset linkage');
  const exposure=doc.body.population_exposure;
  const a=exposure.aggregated_exposure;
  const residual=a.map((v,i)=>v-sum(exposure.country_exposures.map(c=>c.exposure[i])));
  fail(exposure.mmi.every((n,i)=>n===i+1)&&a.every((n,i)=>n===Number(r['mmi_'+(i+1)])),'pop vector');
  fail(sum(residual)===Number(r.sum_residual)&&Math.max(...residual.map(Math.abs))===Number(r.max_abs_bin_residual)
       &&exposure.country_exposures.length===Number(r.country_rows),'reconciliation');
  fail(sum(a.filter((_,i)=>exposure.mmi[i]>=7))===Number(r.pop_vii_plus)&&
       sum(a.filter((_,i)=>exposure.mmi[i]>=8))===Number(r.pop_viii_plus),'cutoff aggregation');
}
console.log('Verified 16 pinned source objects, 15 selections, 150 MMI population bins and country reconciliations');
