import fs from 'node:fs';
import assert from 'node:assert/strict';
const [out, res]=process.argv.slice(2);
const expected=JSON.parse(fs.readFileSync(res,'utf8'));
const profiles=new Map();
let n=0, peakMin=Infinity, peakMax=0;
for (const [name, record] of Object.entries(expected.cases)) {
  for (const [label,wet,route] of [['reference',30,5],['fine',15,1]]) {
    const file=ext=>fs.readFileSync(out+'/'+name+'-'+label+'.'+ext,'latin1');
    const inp=file('inp');
    const rain=inp.split('[TIMESERIES]')[1].split('[REPORT]')[0].trim().split('\n').map(r=>r.trim().split(/ +/));
    assert.equal(rain.length,13);
    const intensities=rain.map(([key,date,time,v],i)=>{
      assert.equal(key,'STORM');assert.equal(date,'01/01/2000');
      assert.equal(time,(i===12?'01:00':'00:'+String(i*5).padStart(2,'0')));
      return Number(v);
    });
    assert.equal(intensities.at(-1),0);
    const samples=intensities.slice(0,-1);
    if(label==='reference')profiles.set(name,samples);
    else assert.deepEqual(profiles.get(name),samples);
    assert.equal(samples.reduce((a,b)=>a+b,0),name==='dry'?0:288);
    assert.match(inp,new RegExp('WET_STEP 00:00:'+String(wet).padStart(2,'0')));
    assert.match(inp,new RegExp('ROUTING_STEP 00:00:'+String(route).padStart(2,'0')));
    assert.match(inp, /\[SUBCATCHMENTS\]\nS1 RG J1 1.0 100.0 100.0 1.0 0/);
    assert.match(inp, /RG INTENSITY 0:05 1.0 TIMESERIES STORM/);
    const balance=file('rpt').match(/Subcatchment Runoff Summary[\s\S]*?^\s*S1\s+(.*)$/m);
    assert(balance);
    const a=balance[1].trim().split(/\s+/).map(Number);
    const r=record[label];
    assert.equal(a.length,10);assert.equal(a[0],record.input_mm);
    assert.equal(a[1]+a[2]+a[3],0);
    assert.equal(a[6],r.runoff_mm);
    assert.equal(a[8],r.peak_lps);
    assert(Math.abs(a[0]-a[6])<=.24);
    assert(Math.abs(r.runoff_continuity_percent)<=1);
    assert.equal(r.warnings.length,0);
    if(label==='fine'&&name!=='dry'){peakMin=Math.min(peakMin,a[8]);peakMax=Math.max(peakMax,a[8])}
    n++;
  }
  const f=record.fine, a=record.reference;
  assert(Math.abs(f.peak_lps-a.peak_lps)<=f.peak_lps*.02);
  assert(Math.abs(f.runoff_mm-a.runoff_mm)<=.24);
  assert.equal(record.solver_equivalence_gate,true);
}
const p=key=>profiles.get(key);
assert.deepEqual(p('falling'),[...p('rising')].reverse());
assert.deepEqual(p('late_pulse'),[...p('early_pulse')].reverse());
assert.deepEqual(p('split_pulse_held'),[96,96,...Array(9).fill(0),96]);
assert.equal(expected.cases.dry.fine.peak_lps,0);
console.log(n+' INP/RPT pairs verified independently; six 24-mm forcings, dry null, both step grids, and rounded summary checks passed. Wet peak range '+peakMin.toFixed(2)+'–'+peakMax.toFixed(2)+' L/s.');
