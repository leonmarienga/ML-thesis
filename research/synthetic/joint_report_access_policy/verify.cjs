'use strict';
const fs = require('fs');
const assert = require('node:assert/strict');
const policyRows = fs.readFileSync('POLICIES.tsv','ascii').trimEnd().split('\n');
const summaryRows = fs.readFileSync('SUMMARY.tsv','ascii').trimEnd().split('\n');
assert.equal(policyRows.shift(),'weight\tj_over_40\tpolicy\tminimum_coverage\tuseful_crates\tutility\tregret');
assert.equal(summaryRows.shift(),'weight\trule\tpolicy\tties\tmin_utility\tnominal_utility\tmax_regret\tmin_missing_utility');
const policies = Array.from({length:125},(_,k)=>k.toString(5).padStart(3,'0'));
const jRange = Array.from({length:11},(_,k)=>k+10);
function gcd(a,b){ return b ? gcd(b,a%b) : a; }
function frac(a,b=4800) {
  const g=gcd(a,b);
  return b===g ? String(a/g) : `${a/g}/${b/g}`;
}
const min=x=>Math.min(...x), max=x=>Math.max(...x);
// 15 times the minimum coverage for each possible action, when open only,
// directly derived from each zone's service fraction (n=3, n=5).
const openCoverage=[[0,5,10,5,0],[0,3,6,5,0]];
const aLoads=[3,3,2,1,0];
let numPolicies=0,numSummary=0;
for(const k of [1,2,4]){
  const jScores=jRange.map(j=>policies.map(p=>{
    const v=[0,0,0];
    const availableCounts=[30-j,j], allCounts=[20,20];
    for(let status=0;status<2;status++){
      for(let demand=0;demand<2;demand++){
        const b=Number(p[status ? demand+1 : 0]);
        assert(aLoads[b]+b<=4);
        const c=openCoverage[demand][b]*availableCounts[status];
        const a=(aLoads[b]*allCounts[status]+Math.min(b,3+2*demand)*availableCounts[status])*15;
        v[0]+=4*c; v[1]+=4*a;
        if(!status) v[2]+=2*(4*c+k*a);
      }
    }
    v.push(v[0]+k*v[1]/4);
    return v;
  }));
  const best=jScores.map(table=>max(table.map(row=>row[3])));
  const byPolicy=policies.map((p,i)=>{
    const v=jScores.map(row=>row[i]);
    const r=v.map((row,z)=>best[z]-row[3]);
    assert.equal(max(r),max([r[0],r[10]]));
    return [min(v.map(row=>row[3])),v[5][3],max(r),min(v.map(row=>row[2]))];
  });
  const wt=frac(k,4);
  for(let z=0;z<11;z++){
    for(let i=0;i<125;i++){
      const [c,v,,u]=jScores[z][i];
      const expected=[wt,10+z,policies[i],frac(c),frac(v),frac(u),frac(best[z]-u)].join('\t');
      assert.equal(policyRows[numPolicies++],expected);
    }
  }
  const nom=max(byPolicy.map(s=>s[1]));
  const rob=max(byPolicy.map(s=>s[0]));
  const reg=min(byPolicy.map(s=>s[2]));
  function matching(col,score) {
    return byPolicy.flatMap((s,i)=>s[col]===score?[i]:[]);
  }
  const a=matching(1,nom), b=matching(0,rob), c=matching(2,reg);
  const suffix=policies[a[0]].slice(1);
  const subgroup=policies.flatMap((p,i)=>p.slice(1)===suffix?[i]:[]);
  const bestMissing=max(subgroup.map(i=>byPolicy[i][3]));
  for(const [rule,i,ties] of [['nominal',a[0],a.length],['maximin',b[0],b.length],['minimax_regret',c[0],c.length],
    ['subgroup',subgroup.find(i=>byPolicy[i][3]===bestMissing),'-'],['overflow',policies.indexOf('1'+suffix),'-']]){
    assert.equal(summaryRows[numSummary++],[wt,rule,policies[i],ties,...byPolicy[i].map(n=>frac(n))].join('\t'));
  }
}
assert.deepEqual([numPolicies,numSummary],[policyRows.length,summaryRows.length]);
console.log(JSON.stringify({policy_law_rows:numPolicies,summary_rows:numSummary,method:'independent_integer_state_reduction',passed:true}));
