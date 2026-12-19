import fs from 'node:fs';
import assert from 'node:assert/strict';
const [src,result] = process.argv.slice(2);
const expected = JSON.parse(fs.readFileSync(result,'utf8'));
const lines = fs.readFileSync(src,'utf8').trimEnd().split(/\r?\n/).slice(1).map(x=>x.split(','));
assert.equal(lines.length,3008);
assert(lines.every(r=>r.length===14&&/^(2019|202[0-4])$/.test(r[1])));
const set=(a,f)=>new Set(a.map(f));
const arms={}, matches={};
for (const name of Object.keys(expected.arms)) {
  const data=lines.filter(r=>r[6]===name);
  assert.equal(data.length,376);
  assert.equal(set(data,r=>r[0]).size,376);
  const positive = data.filter(r=>Number(r[5])>=3);
  const groups = set(data,r=>r[3]), positiveGroups = set(positive,r=>r[3]);
  assert.deepEqual([data.length,groups.size,positive.length,positiveGroups.size],
    [expected.declarations,expected.episodes,expected.positive_declarations,expected.positive_episodes]);
  const score=r=>Number(r[11])+Number(r[12])+Number(r[13]);
  const flagged=data.filter(a=>{
    const y=data.filter(b=>a[1]===b[1]), lim=Math.ceil(y.length/10);
    return y.filter(b=>score(b)>score(a)||(score(b)===score(a)&&Number(b[0])<Number(a[0]))).length<lim;
  });
  const fids=set(flagged,r=>r[0]);
  const episodes=set(flagged,r=>r[3]);
  const any=new Set([...episodes].filter(g=>positiveGroups.has(g)));
  const actual=flagged.filter(r=>Number(r[5])>=3);
  const direct=set(actual,r=>r[3]);
  const all=[...positiveGroups].filter(g=>positive.every(r=>r[3]!==g||fids.has(r[0])));
  arms[name]={alerts:flagged.length,positive_declarations:actual.length,alerted_episodes:episodes.size,
    positive_episode_any_member:any.size,positive_episode_positive_member:direct.size,
    positive_episode_all_positive_members:all.length,negative_episode_alerts:episodes.size-any.size,
    negative_declaration_alerts_in_positive_episodes:flagged.filter(r=>Number(r[5])<3&&positiveGroups.has(r[3])).length};
  matches[name]={any,direct};
}
assert.deepEqual(arms,expected.arms);
const later=matches.T72_action_proxy, diff=(a,b)=>[...a].filter(x=>!b.has(x)).length;
for(const [arm,e] of Object.entries(expected.overlaps)){
  const a=matches[arm];
  assert.deepEqual([diff(later.direct,a.direct),diff(a.direct,later.direct),diff(later.any,a.any),diff(a.any,later.any)],
    [e.direct_72_only,e.direct_earlier_only,e.any_member_72_only,e.any_member_earlier_only]);
}
console.log('All grouped metrics and paired overlaps independently reproduced');
