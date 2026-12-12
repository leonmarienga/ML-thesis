/* Independent review of the selected bulletin log and clock fixtures. */
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const j=JSON.parse(readFileSync(new URL('RESULTS.json',import.meta.url),'utf8'));
assert.equal(j.fire_zone,'HIZ218');
assert.equal(j.bulletins.length,12);
const clean=j.bulletins.map(b=>{
  assert.equal(Date.parse(b.issued_utc),Date.parse(b.issued_hst));
  const retained=b.commands.filter(x=>x.action!=='UPG');
  assert.equal(retained.length,1);
  return [Date.parse(b.issued_utc),retained[0]];
});
assert.deepEqual(clean.map(([,b])=>b.action),['NEW','CON','CON','NEW','CON','CON','CON','EXT','CON','CON','EXT','CAN']);
assert.deepEqual(j.bulletins[3].commands.map(x=>[x.action,x.kind]),[['UPG','watch'],['NEW','warning']]);
assert.equal(new Set(clean.map(([,b])=>b.valid_start)).size,1);
assert.deepEqual([7,10].map(i=>clean[i][1].valid_end),['2023-08-10T04:00Z','2023-08-10T16:00Z']);
const sent=Math.trunc((Date.parse('2023-08-07T16:00Z')-clean[3][0])/6e4);
assert.equal(sent,165);
assert.equal((Date.parse('2023-08-09T00:55Z')-clean[3][0])/6e4,2140);
assert.equal((Date.parse(clean[11][1].valid_end)-clean[11][0])/6e4,551);

const states=['no_prior_bulletin_in_subset','watch_announced','watch_announced','warning_announced',
'warning_announced','warning_in_selected_window','warning_in_selected_window','warning_in_selected_window',
'warning_in_selected_window','warning_in_selected_window','warning_in_selected_window',
'warning_in_selected_window','warning_in_selected_window','warning_in_selected_window',
'warning_in_selected_window','warning_in_selected_window','warning_in_selected_window',
'warning_in_selected_window','warning_cancelled','warning_cancelled'];
for(const [i,[cutoff,chosen,status]] of j.replay.entries()){
 const t=Date.parse(cutoff);
 const n=clean.findIndex(([issue])=>issue>t);
 const version=(n<0?clean.length:n)-1;
 assert.equal(chosen,version<0?null:j.bulletins[version].issued_utc);
 assert.equal(status,states[i]);
 if(status==='warning_in_selected_window')assert.ok(t>=Date.parse(clean[version][1].valid_start)&&t<Date.parse(clean[version][1].valid_end));
}
assert.equal(j.replay.length,20);
console.log('12 bulletin editions, 20 issue-validity cutoffs, HST conversion, extension and cancellation agree.');
