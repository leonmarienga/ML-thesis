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
  runInNewContext(script,{TextDecoder,TextEncoder,document:{getElementById:key=>doc[key],createElement:name=>new Element(name)}});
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

const csvFixture=readFileSync(new URL('fixtures/aggregate-demo.csv',import.meta.url),'utf8');
const file = raw => {
  const bytes=typeof raw==='string'?new TextEncoder().encode(raw):raw;
  return {size:bytes.length,arrayBuffer:()=>Promise.resolve(bytes.buffer)};
};
const choose = async (doc, f) => {
  doc.csvFile.files=[f];
  await doc.csvFile.events.change();
};
const visible = doc => doc.csvRows.children.map(card=>card.children.map(x=>x.textContent).join(' '));

test('CSV preview parses quoted labels and preserves missing, zero and negative metrics',async()=>{
  const {doc,values}=setup();
  const prior=values('timing:T72_action_proxy');
  await choose(doc,file('\uFEFF'+csvFixture.replace(/\n/g,'\r\n')));
  assert.match(doc.csvStatus.textContent,/2 unverified aggregate rows/);
  assert.match(visible(doc)[0],/Illustrative, North.*70\.00%.*66\.00%.*\$128\.50.*Not supplied/);
  assert.match(visible(doc)[1],/Illustrative South.*Not supplied.*Not supplied.*\$0\.00.*-0\.1250/);
  assert.equal(values('timing:T72_action_proxy'),prior);
  assert.equal(doc.panel.children.length,6);
  assert.equal(doc.goalValue.textContent,'80%');
  assert.equal(doc.csvRows.children.some(x=>'arm' in x.dataset),false);
});

test('invalid and disallowed data clear the entire prior preview',async()=>{
  const {doc}=setup();
  const [h]=csvFixture.split('\n');
  const row='Mock,2020,2024,20,0.7,,,';
  const bad=[
    [h+'\n'+row+'\nBad,2020,2025,20,0.7,,,',/Later years/],
    [h+',declaration_id\n'+row+',DR-100',/aggregate header/],
    [h+'\nDR-100,2020,2024,20,0.7,,,',/plain model name/],
    [h+'\nMock,2020,2024,1,0.7,,,',/cohort size/],
    [h+'\nMock,2020,2024,20,1.2,,,',/allowed range/],
    [h+'\nMock,2020,2024,20,,,,',/at least one/],
    [h+'\nMock,2020,2024,20,=A1,,,',/plain decimals/],
    [h+'\nMock,2020,2024,20,,,-5,',/allowed range/],
    [h+'\nMock,2020,2024,20,,,,1.1',/allowed range/],
    [h+'\nMock,2020,2024,20,,,,\n'+row,/at least one/],
    [h+'\n'+row+'\n'+row,/Duplicate model/],
    [h+'\n"Unclosed,2020,2024,20,0.7,,,',/Malformed/],
    [new Uint8Array([0xff,0xfe,0xfd]),/valid UTF-8/]
  ];
  for(const [text,pattern] of bad){
    await choose(doc,file(csvFixture));
    assert.equal(visible(doc).length,2);
    await choose(doc,file(text));
    assert.equal(visible(doc).length,0);
    assert.match(doc.csvStatus.textContent,pattern);
  }
  await choose(doc,{size:65537,arrayBuffer:()=>assert.fail('must not read oversized file')});
  assert.match(doc.csvStatus.textContent,/64 KiB/);
});

test('clearing or replacing a pending read invalidates its eventual result',async()=>{
  const {doc}=setup();
  const raw=file(csvFixture);
  let finish;
  const pending={size:raw.size,arrayBuffer:()=>new Promise(resolve=>{finish=resolve;})};
  const first=choose(doc,pending);
  doc.csvClear.events.click();
  finish(await raw.arrayBuffer());
  await first;
  assert.equal(doc.csvStatus.textContent,'No preview loaded.');
  assert.equal(visible(doc).length,0);
  const next=choose(doc,pending);
  await choose(doc,file('invalid header'));
  finish(await raw.arrayBuffer());
  await next;
  assert.match(doc.csvStatus.textContent,/Preview cleared/);
  assert.equal(visible(doc).length,0);
});
