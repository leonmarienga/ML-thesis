"""Recalculate screen ranks, quotas and reported counts from the exported ledger."""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path(sys.argv[1])
source = root/"screen_scores.csv"
with source.open(newline="") as fh:
    rows = list(csv.DictReader(fh))
result = json.loads((root/"screen_results.json").read_text())
assert result["score_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
assert len(rows) == len({(r["fyDeclared"],r["disasterNumber"]) for r in rows}) == 376
assert len({r["event_group"] for r in rows}) == 325
assert all(r["positive"] == str(float(r["target"])>=50_000_000) for r in rows)
assert sum(r["positive"]=="True" for r in rows) == 13
by_year = defaultdict(list)
for row in rows:
    by_year[row["fyDeclared"]].append(row)
assert sorted(by_year)==[str(x) for x in range(2019,2025)]
names=("fixed6","binary_trees","binary_logit")
comparisons=0
for q in (5,10,15):
    for name in names:
        col=f"alert{q}_{name}"
        arm=result["results"][str(q)][name]
        total=Counter()
        for year,members in sorted(by_year.items()):
            ordered=sorted(members,key=lambda r:(-float(r[f"score_{name}"]),int(r["disasterNumber"])))
            quota=-(-len(ordered)*q//100)
            counter=Counter(n=len(ordered))
            for i,r in enumerate(ordered,1):
                eligible=r["positive"]=="True"
                assert int(r[f"rank_{name}"])==i
                assert r[col]==str(i<=quota)
                counter.update(dict(positives=eligible,alerts=i<=quota,
                                    tp=eligible and i<=quota,fp=(not eligible) and i<=quota,
                                    fn=eligible and i>quota))
            total.update(counter)
            assert all(arm["per_year"][year][k]==v for k,v in counter.items())
            comparisons+=1
        assert all(arm[k]==v for k,v in total.items())
        assert arm["precision"]==total["tp"]/total["alerts"]
        assert arm["recall"]==total["tp"]/total["positives"]

for name in names[1:]:
    info=result["primary_contrasts"][name]
    delta={}
    support={}
    for row in rows:
        if row["positive"]!="True":
            continue
        ep=row["event_group"]
        support[ep]=support.get(ep,0)+1
        delta[ep]=delta.get(ep,0)+(row[f"alert10_{name}"]=="True")-(row["alert10_fixed6"]=="True")
    n=sum(support.values())
    d=sum(delta.values())
    assert info["positive_episodes"]==len(support)
    assert info["delta_tp"]==d and info["delta_recall"]==d/n
    leaves=[(d-delta[g])/(n-support[g]) for g in support]
    assert info["leave_positive_episode_out_range"]==[min(leaves),max(leaves)]
print(json.dumps({"verified_year_arm_quota_cells":comparisons,"verified_aggregate_arm_quota_cells":9,
                  "verified_paired_contrasts_and_deletions":2,"cases":len(rows)},sort_keys=True))
