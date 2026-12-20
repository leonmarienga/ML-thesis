import {readFileSync,writeFileSync} from 'node:fs';
import {loadGuard} from '../comparison_guard/guard.mjs';

const guard = loadGuard();
const rows = new Map(guard.rows.map(row=>[row.id,row]));
const labels = {
  accuracy: 'Exact six-band accuracy', macro_precision: 'Macro precision', macro_f1: 'Macro F1',
  mae_usd: 'Overall MAE (USD)', tail_mae_usd: 'MAE for actual obligations ≥ $50M (USD)', r2: 'R² (USD model)',
  alert50_recall: 'Binary recall at $50M', alert50_precision: 'Binary precision at $50M'
};
const bands = ['$0 to <$100K','$100K to <$1M','$1M to <$50M','$50M to <$200M','$200M to <$500M','$500M and above'];
for(const [i,band] of bands.entries()) for(const kind of ['recall','precision','f1'])
  labels['band'+(i+1)+'_'+kind] = 'Band '+(i+1)+' '+(kind==='f1'?'F1':kind)+' · '+band;

const earlyLate = ['fixed_metadata_purged_forward','T0_action_proxy','T72_action_proxy'];
const ids = (scope, arms) => arms.map(x=>scope+':'+x);
const bandcount = guard.rows.filter(x=>x.study==='band-count').map(x=>x.id);
const allClass = ['accuracy','macro_precision','macro_f1','mae_usd','r2',...Object.keys(labels).filter(x=>x.startsWith('band'))];
const alert = ['alert50_recall','alert50_precision'];
const specs = [
  ['class','Declaration vs. +72 h','timing',ids('timing',earlyLate),allClass,'Matched archive rows; descriptive timing. Original action dates are proxies, not proof that the information was seen.'],
  ['quota','Equal review effort','timing',ids('quota',earlyLate),alert,'Forty declarations reviewed per arm, summed across fiscal-year batches. This is not an online queue.'],
  ['argmax','Argmax alert workload','workload-tradeoff',ids('timing',earlyLate),alert,'An upper-three-band prediction triggers review. The number of alerts varies by arm; this is not equal workload.'],
  ['dollars','Matched dollar errors','rank',bandcount,['mae_usd','tail_mae_usd','r2'],'Rank within the matched band-count experiment only. Its fixed-six arm is not the original six-band model or Track A.'],
  ['dollaralerts','Predicted-dollar alert workload','workload-tradeoff',bandcount,alert,'Predicted amount ≥ $50M triggers review. Different from an upper-three-band prediction or a fixed review quota.'],
  ['ablation','Metadata ablation','rank',ids('timing',['fixed_metadata_purged_forward','metadata_without_program_flags']),allClass,'One matched archive contrast at the same information cutoff. Not a claim of independent improvement.']
];
const bandsSupports = id=>rows.get(id).values;
const panels = specs.map(([id,label,mode,selected,metrics,note])=>{
  if(new Set(selected).size!==selected.length) throw Error('duplicate panel row');
  return {id,label,mode,note,metrics:metrics.map(key=>{
    const known = selected.filter(arm=>Number.isFinite(bandsSupports(arm)[key]?.value));
    let verdict = known.length>=2 ? guard.compare(known,key,mode) : null;
    if(verdict?.status==='separate') throw Error(id+' '+key+' refused by guard: '+verdict.code);
    const missing = selected.filter(x=>!known.includes(x)).map(x=>{
      const {id,label,clock,availability,source,workload} = rows.get(x);
      return {id,label,clock,availability,source,workload:key.startsWith('alert50_')?workload:null};
    });
    return {key,label:labels[key],ranked:verdict?.ranked??false,items:verdict?.items??[],missing};
  })};
});
const historical=rows.get('historical:track-a');
const fixed={accuracy:historical.values.accuracy,source:historical.source,caveat:historical.caveat};
const data=JSON.stringify({panels,historical:fixed}).replace(/</g,'\\u003c');
const template=readFileSync(new URL('viewer.template.html',import.meta.url),'utf8');
if(template.split('@@VERIFIED_DATA@@').length!==2) throw Error('template data marker');
if(template.split('@@CSV_PREVIEW@@').length!==2) throw Error('CSV preview marker');
const csv=readFileSync(new URL('csv-preview.js',import.meta.url),'utf8');
if (/<\/script/i.test(csv)) throw Error('Invalid embedded script boundary');
const html=template.replace('@@VERIFIED_DATA@@',()=>data).replace('@@CSV_PREVIEW@@',()=>csv);
writeFileSync(process.argv[2]??new URL('Viewer.html',import.meta.url),html,'utf8');
