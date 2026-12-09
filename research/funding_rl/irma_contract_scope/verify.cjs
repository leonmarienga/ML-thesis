const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {createHash}=require('node:crypto');
const r=JSON.parse(readFileSync('records.json'));
const o=JSON.parse(readFileSync('OUTPUT.json'));
const raw=readFileSync(process.argv[2]);
assert.equal(createHash('sha256').update(raw).digest('hex'),r.gao_html_sha256);
const t=raw.toString('utf8').replace(/<[^>]*>/g,' ').replace(/\s+/g,' ');
const find=(s)=>t.match(s)?.[1];
const all=+find(/federal agencies obligated about \$([0-9]+) million on contracts to support response and recovery efforts related to Hurricane Irma/);
const fema=+find(/In response to Hurricane Irma, FEMA reported obligations through its advance contracts of approximately \$([0-9]+) million/);
const corps=t.match(/reported obligations in response to Hurricane Irma on its advance contracts of approximately \$([0-9]+) million for temporary power, \$([0-9]+) million for temporary roofing, and \$([\d,]+) for debris removal/);
const amounts=[all*1e6,fema*1e6,+corps[1]*1e6,+corps[2]*1e6,+corps[3].replace(',','')];
const band=(n)=>[100000,1000000,50000000,200000000,500000000].reduce((sum,b)=>sum+(n>=b),1);
assert.deepEqual(o.counterfactual_contract_bands_if_mistyped,r.reported_contract_obligations.map((x,i)=>[x.id,amounts[i],band(amounts[i])]));
for(const [d,asOf,publication,receipt] of o.documentary_only_allowance){
  let n=0, p=0;
  for(const row of r.jacksonville_counts){
    if(Date.parse(row.as_of)<=Date.parse(d))n++;
    if(Math.max(Date.parse(row.as_of),Date.parse(r.jacksonville_article_date))<=Date.parse(d))p++;
  }
  assert.equal(r.recipient_time,null);assert.deepEqual([asOf,publication,receipt],[n,p,0]);
}
assert.equal((Date.parse(r.gao_report_date)-Date.parse(r.data_cutoff))/86400000,o.report_cutoff_to_publication_calendar_days);
assert.equal((Date.parse(r.jacksonville_article_date)-Date.parse(r.jacksonville_counts[0].as_of))/86400000,o.first_asof_to_article_calendar_days);
assert.equal(new Set(r.decl_links.map(x=>x.ref)).size,5);assert.equal(o.matched_signed_net_obligation_rows,0);
console.log('Independent parse: five scoped amounts, five declaration candidates, three receipt comparisons, zero new signed labels.');
