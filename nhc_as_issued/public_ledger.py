"""Output human-readable cutoff ledger without reproducing bulletin text."""
import json,sys,csv
r=json.load(open(sys.argv[1]))
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['event','storm_id','lead_hours','cutoff','status','number','index_nominal','nhc_url','nhc_sha256','matching_iem_ids','matching_iem_wmo','matching_iem_clock'])
for x in [*r['cutoff_cases'],r['correction_stress']]:
    w.writerow([*(x.get(k) for k in ('event','storm_id','lead_hours','cutoff','status','advisory_number','index_nominal','nhc_url','nhc_sha256')),
        *(';'.join(m[k] or '' for m in x.get('iem_matches',[])) for k in ('id','wmo','iem_clock'))])
