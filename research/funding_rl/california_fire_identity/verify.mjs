import {readFileSync} from 'node:fs';
function verify(d){
 const check=(p)=>{if(!p)throw Error("identity/arithmetic mismatch")};
 const band=(cents,top)=>[0,1e7,1e8,5e9,2e10,top].filter(x=>cents>=x).length;
 for(const c of d.cases){
  const [y,m]=c.declaration.split('-').map(Number);
  check(c.fy===y+Number(m>=10));
  check((Date.parse(d.gao_cutoff)-Date.parse(c.declaration))/86400000===c.age_days);
  check(c.gao.reduce((x,y)=>x+y,0)===c.gao_total_usd&&c.gao_total_usd*100-c.target_cents===c.gao_excess_over_archive_cents);
  check(band(c.target_cents,5e10)===c.bands.frozen&&band(c.target_cents,1e11)===c.bands.revised&&band(c.gao_total_usd*100,1e11)===c.bands.invalid_gao_revised);
 }
 check(d.cases[0].dr!==d.cases[1].dr&&d.cases[0].fy===Number(d.cases[1].declaration.slice(0,4)));
}
verify(JSON.parse(readFileSync(new URL('case_checks.json',import.meta.url),'utf8')));
console.log('Verified fiscal years, maturity differences, GAO arithmetic and band labels.');
