"""Fictional donor-sharing discharge targets, with exact integer arithmetic."""
from itertools import product
import json

# Six sensor-supported values, and two withheld values with independent truth.
observed = (9, 11, 10, 12, 11, 10)
robust = (10, 10, 10, 11, 11, 10)
donor = (13, 14, 13, 15, 14, 13)
missing_robust = (12, 14)
missing_donor = (24, 26)
def loss(p, y): return sum(abs(a-b) for a,b in zip(p,y,strict=True))
base = loss(donor,observed)-loss(robust,observed)
unknown=(range(8,31),range(8,31))
truth_deltas=[base+loss(missing_donor,g)-loss(missing_robust,g) for g in product(*unknown)]
endpoint=(min(truth_deltas),max(truth_deltas))
# Corrected publication is permitted for retrospective description, but
# downstream donor-dependent labels are not independent checks of that donor.
revisions=[]
for err_a,err_b in product(range(-8,9),repeat=2):
    fill=(missing_donor[0]+err_a,missing_donor[1]+err_b)
    delta=base+loss(missing_donor,fill)-loss(missing_robust,fill)
    revisions.append(delta)
assert endpoint[0]<0<endpoint[1]
assert base>0
out={
 "supported_intervals":6,"unknown_intervals":2,
 "supported_sae_donor_minus_robust":base,
 "donor_copy_sae_delta":base-loss(missing_robust,missing_donor),
 "reference_grid_pairs":len(revisions),
 "reference_grid_prefers_donor":sum(x<0 for x in revisions),
 "reference_grid_ties":sum(x==0 for x in revisions),
 "unknown_truth_grid_pairs":len(truth_deltas),
 "unknown_truth_sae_delta_bounds":endpoint,
 "known_only_alternative_example_delta":base+loss(missing_donor,(12,15))-loss(missing_robust,(12,15)),
}
print(json.dumps(out,indent=2))
