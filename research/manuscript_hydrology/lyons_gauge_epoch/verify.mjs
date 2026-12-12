import { strict as a } from 'node:assert';
import { readFileSync } from 'node:fs';
const get = p => JSON.parse(readFileSync(new URL(p,import.meta.url)));
const x=get('EVIDENCE.json'), r=get('RESULTS.json');
a.equal(x.gap_calendar_days_first,'2013-09-12');
a.equal(x.gap_calendar_days_last,'2013-09-25');
a.equal(r.affected_calendar_dates_inclusive,25-12+1);
a.equal(r.rating_header_precedes_installation_calendar_days,26-13);
const [a0,b,c,d] = x.indirect_cfs.map(q=>q.nominal_cfs);
a.deepEqual([a0,b,c,d],[19600,23000,23300,23800]);
a.equal(r.reconstruction_spread_cfs,d-a0);
a.deepEqual(r.usgs_assigned_range_cfs,[d-2380,d+2380]);
a.deepEqual(r.threshold_illustration, {
  20000:{nominal_at_or_above:3,usgs_assigned_range:'entirely_at_or_above'},
  23500:{nominal_at_or_above:1,usgs_assigned_range:'straddles'},
  26000:{nominal_at_or_above:0,usgs_assigned_range:'straddles'}
});
a.equal(r.independent_episodes,1);
a.equal(r.retrospective_variants,4);
a.equal(r.eligible_operational_peak_rows,0);
