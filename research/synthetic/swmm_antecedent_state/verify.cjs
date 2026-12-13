// Independently compare all reported series to the frozen output and rainfall inputs.
const fs=require('node:fs'), path=require('node:path'), a=require('node:assert/strict');
const j=JSON.parse(fs.readFileSync(process.argv[3],'utf8')), dir=process.argv[2];
a.equal(j.rows.length,48);a.equal(new Set(j.rows.map(r=>r.id)).size,48);
a.deepEqual(j.common_window,['00:00:00','03:59:00']);a.equal(j.samples,240);
const gaps={none:null,half_hour:30,six_hours:360,day:1440};
for(const r of j.rows){
  const read=e=>fs.readFileSync(path.join(dir,r.id+'.'+e),'utf8');
  const rain=[...read('inp').matchAll(/^STORM (\d\d)\/(\d\d)\/2000 (\d\d):(\d\d) (\d+)$/gm)];
  a.equal(rain.length,625);
  for(let i=0;i<rain.length;i++){
    const [_,m,d,h,mm,v]=rain[i], minute=(+d-3)*1440+60*(+h)+(+mm),gap=gaps[r.gap];
    a.equal(+m,1);a.equal(minute,-2880+i*5);
    a.equal(+v,r.probe&&minute>=0&&minute<30?36:gap!==null&&minute< -gap&&minute>=-gap-30?40:0);
  }
  const report=read('rpt');
  a.ok(!/\b(?:ERROR|WARNING)\s+\d+/.test(report));
  const runoff=report.split('<<< Subcatchment S1 >>>')[1].split('<<<')[0];
  const vals=[...runoff.matchAll(/^\s*01\/03\/2000\s+(\d\d:\d\d:\d\d)\s+[-.\d]+\s+[-.\d]+\s+([-.\d]+)[ \t]*$/gm)];
  a.equal(vals.length,j.samples);
  a.equal(vals[0][1],j.common_window[0]);a.equal(vals.at(-1)[1],j.common_window[1]);
  const q=vals.map(x=>+x[2]);
  a.equal(Math.max(...q),r.peak_lps);
  a.equal(q[0],r.at_first_lps);
  let volume=0;
  for(let i=1;i<q.length;i++){volume+=(q[i-1]+q[i])*.03}
  a.ok(Math.abs(volume-r.trapezoidal_m3)<1e-6);
}
console.log('48 forcing histories and sampled S1 time series reconciled independently.');
