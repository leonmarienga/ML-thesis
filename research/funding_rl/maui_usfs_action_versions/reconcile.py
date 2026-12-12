"""Check contiguous versions and dated form actions; not an availability replay."""
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
import json

rows = json.loads(Path(__file__).with_name("ACTIONS.json").read_text())
groups = defaultdict(list)
for row in rows:
    groups[row["stable_assignment"]].append(row)
action_ids = {r["ifmis_action"] for r in rows}
assert len(action_ids) == len(rows)
for group in groups.values():
    balance, predecessor = 0, None
    for seq, row in enumerate(sorted(group, key=lambda r: r["amendment"])):
        assert row["amendment"] == seq and row["previous_ifmis_action"] == predecessor
        balance += row["action_cents"]
        assert row["cumulative_cents"] == balance
        predecessor = row["ifmis_action"]

origin = date(2023, 8, 10)
summary = dict(
    forms=len(rows), assignments=len(groups), zero_delta=sum(r["action_cents"]==0 for r in rows),
    printed_later=sum(r["obligated_date"] < r["form_printed_clock"][:10] for r in rows),
    original_action_cents=sum(r["action_cents"] for r in rows if not r["amendment"]),
    amendment_action_cents=sum(r["action_cents"] for r in rows if r["amendment"]),
    documented_action_cents=sum(r["action_cents"] for r in rows),
    naive_all_cumulatives_cents=sum(r["cumulative_cents"] for r in rows),
    max_version_cumulative_cents=sum(max(g,key=lambda r:r["amendment"])["cumulative_cents"] for g in groups.values()),
    cutoff_cents={str(day):sum(r["action_cents"] for r in rows
                              if date.fromisoformat(r["obligated_date"]) <= origin + timedelta(days=day))
                  for day in (0,7,21,30,35,49,120)},
)
assert summary["documented_action_cents"] == summary["max_version_cumulative_cents"]
print(json.dumps(summary,sort_keys=True))
