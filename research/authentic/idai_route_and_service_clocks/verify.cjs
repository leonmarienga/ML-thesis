const counts=[0,0,0,0];
for(let days=1;days<=3;days++)for(let a=0;a<96;a++)for(let b=0;b<96;b++){
  const delta=96*days+b-a;
  counts[2*(delta>=192)+(delta>=96&&(days!==1||a<=56))]++;
}
const header='passes_march22_sop,passes_march26_bulletin,fictional_slots\n';
const expected=header+counts.map((n,i)=>[i>>1,i%2,n].join(',')).join('\n')+'\n';
if(require('fs').readFileSync('FIXTURE.csv','utf8')!==expected)throw Error('parity');
console.log('27,648 fictional slots; all four category totals match.');
