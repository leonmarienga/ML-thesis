"""Independent Decimal check using the separately reviewed source cells."""
from decimal import Decimal as D
import json
from pathlib import Path

x = json.loads(Path("RESULTS.json").read_text())
# Different rendition of the same GAO report, not another accounting source.
# Each tuple is DR, MA incl/excl, all DRF incl/excl.
cases = (
    ("DR-1602", (847,847), (9578,9331)),
    ("DR-1603", (2742,328), (32337,3848)),
    ("DR-1604", (1207,13), (10246,236)),
    ("DR-1605", (383,320), (2456,1433)),
)
for i,k,totals in ((1,"mission_assignments",((4143,472),(5761,2090))),
                   (2,"all_drf",((44867,5097),(80349,40579)))):
    states = {}
    for row in cases:
        a,b = map(D,row[i])
        low = (a-D("0.5")) - (b+D("0.5"))
        high = (a+D("0.5")) - (b-D("0.5"))
        assert [low,high] == x[k]["state_difference_outer_bounds_if_nearest_million"][row[0]]
        states[row[0]] = a-b
    assert sum(states.values()) == x[k]["sum_state_printed_differences"]
    assert tuple(a-b for a,b in totals) == tuple(x[k]["national_printed_cell_differences"].values())
    for pad in (1,2):
        for threshold in (50,200,500):
            possible = [{y>=threshold for y in (v-pad,v+pad)} for v in states.values()]
            assert [sum(p=={True} for p in possible),sum(True in p for p in possible)] == x[k]["state_threshold_counts_under_rounding_sensitivity"][str(pad)][str(threshold)]
assert x["mission_assignments"]["joint_episode_outer_bounds_if_nearest_million"] == [3670,3672]
assert x["all_drf"]["joint_episode_outer_bounds_if_nearest_million"] == [39769,39771]
assert x["major_declarations"]==4 and x["hazard_episodes"]==1 and x["admitted_signed_outcomes"]==0
print("Checked 16 state and 8 national cells, 8 state intervals, 2 episode envelopes and 12 classification count pairs.")
