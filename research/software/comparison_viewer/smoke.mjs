import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {spawnSync} from 'node:child_process';
import {runInNewContext} from 'node:vm';
const html=readFileSync(new URL('Viewer.html',import.meta.url),'utf8');
class Element {
  constructor(tag, value='') {Object.assign(this,{tag,value,children:[],dataset:{},style:{},events:{},textContent:''});}
  append(...nodes){this.children.push(...nodes);if(this.tag==='select'&&!this.value)this.value=this.children[0]?.value;}
  replaceChildren(...nodes){this.children=[];if(this.tag==='select')this.value='';this.append(...nodes);}
  addEventListener(k,v){this.events[k]=v;}
  setAttribute(k,v){this[k]=v;}
  fire(type,value){this.value=value;this.events[type]();}
}
const setup=()=>{
  const doc=Object.fromEntries([...html.matchAll(/<([a-z]+)\b[^>]*?\bid="([A-Za-z]\w*)"[^>]*?>/g)].map(([,tag,id])=>[id,new Element(tag,id==='goal'?'80':'')]));
  const script=/<script>([\s\S]+)<\/script>/.exec(html)[1];
  runInNewContext(script,{document:{getElementById:key=>doc[key],createElement:name=>new Element(name)}});
  const arm=id=>doc.rows.children.find(x=>x.dataset.arm===id);
  const values=id=>arm(id).children.map(x=>x.textContent).join(' ');
  const panel=v=>doc.panel.fire('change',v);
  const metric=v=>doc.metric.fire('change',v);
  return {doc,arm,values,panel,metric};
};
test('deterministic single-file build needs no runtime network or external script',()=>{
  const path=mkdtempSync(join(tmpdir(),'viewer-test-'));
  try{
    const output=join(path,'Viewer.html');
    const p=spawnSync(process.execPath,[new URL('build.mjs',import.meta.url).pathname,output]);
    assert.equal(p.status,0,p.stderr.toString());
    assert.equal(readFileSync(output,'utf8'),html);
    assert.doesNotMatch(html,/<(?:script|link|iframe|img)\b[^>]*?\b(?:src|href)=/i);
    assert.doesNotMatch(html,/\b(?:fetch|XMLHttpRequest)\(/);
  }finally{rmSync(path,{recursive:true});}
});
test('archive stays separate, timing denominators and slider agree with approved data',()=>{
  const {doc,arm,values,metric}=setup();
  assert.match(doc.historicalValue.textContent,/91\.01% \(830\/912\)/);
  assert.equal(arm('historical:track-a'),undefined);
  assert.match(values('timing:fixed_metadata_purged_forward'),/46\.01%.*173\/376/);
  assert.match(values('timing:T72_action_proxy'),/64\.10%.*241\/376/);
  metric('band6_recall');
  assert.match(values('timing:fixed_metadata_purged_forward'),/33\.33%.*1\/3/);
  assert.match(values('timing:T72_action_proxy'),/0\.00%.*0\/3/);
  assert.equal(doc.goalValue.textContent,'80%');
  doc.goal.fire('input','79');
  assert.equal(doc.goalValue.textContent,'79%');
  for(const row of doc.rows.children)assert.equal(row.children.find(x=>x.className==='track').children[1].style.left,'79%');
});
test('equal and varying workloads do not get ranked',()=>{
  const {doc,values,panel}=setup();
  panel('quota');
  assert.match(doc.meaning.textContent,/not a ranking/);
  assert.match(values('quota:fixed_metadata_purged_forward'),/11\/13.*Alerts reviewed: 40/);
  assert.match(values('quota:T72_action_proxy'),/13\/13.*Alerts reviewed: 40/);
  panel('argmax');
  assert.match(doc.meaning.textContent,/not a ranking/);
  assert.match(values('timing:fixed_metadata_purged_forward'),/10\/13.*Alerts reviewed: 45/);
  assert.match(values('timing:T72_action_proxy'),/9\/13.*Alerts reviewed: 23/);
});
test('dollar ranking and missing metrics agree with aggregate inputs',()=>{
  const {doc,values,panel,metric}=setup();
  panel('dollars');
  assert.match(doc.meaning.textContent,/Matched historical ranking/);
  assert.match(values(doc.rows.children[0].dataset.arm),/\$19,508,000/);
  assert.match(values(doc.rows.children.at(-1).dataset.arm),/\$88,095,000/);
  metric('r2');
  assert.equal(doc.rows.children.filter(x=>x.children[1].textContent==='Not available').length,8);
  assert.match(doc.meaning.textContent,/No verified comparison/);
  panel('dollaralerts');metric('alert50_precision');
  assert.match(values('band-count:6'),/Not available.*Alerts reviewed: 0/);
  panel('ablation');
  assert.equal(doc.rows.children.length,2);
});
