import csv, json, math, pathlib, sys
from collections import defaultdict
ARMS = ("fixed_metadata_purged_forward", "T0_action_proxy", "T72_action_proxy")
YEARS = tuple(range(2019, 2025))
EXPECTED_FIELDS = ("disasterNumber,fyDeclared,incidentType,event_group,target,actual_band,variant,amount_usd,p_0,p_1,p_2,p_3,p_4,p_5").split(",")

def evaluate(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != EXPECTED_FIELDS:
            raise ValueError("invalid archive header")
        rows = list(reader)
    if len(rows) != 3008 or any(int(r["fyDeclared"]) not in YEARS for r in rows):
        raise ValueError("unexpected archive size or year")
    data = {}
    for arm in ARMS:
        cases = {}
        for r in rows:
            if r["variant"] != arm:
                continue
            k = int(r["disasterNumber"])
            group = r["event_group"]
            year = int(r["fyDeclared"])
            band = int(r["actual_band"])
            p = [float(r[f"p_{j}"]) for j in range(6)]
            if (not group or k in cases or not 0 <= band <= 5 or
                any(not 0 <= v <= 1 for v in p) or abs(sum(p)-1)>1e-8):
                raise ValueError("invalid model row")
            score = p[3]+p[4]+p[5]
            cases[k] = (group, year, band, score)
        data[arm] = cases
    roster = {k:v[:3] for k,v in data[ARMS[0]].items()}
    if len(roster)!=376 or any({k:v[:3] for k,v in a.items()}!=roster for a in data.values()):
        raise ValueError("cohort mismatch")
    groups = {g for g,_,_ in roster.values()}
    pos_cases = {k for k,(_,_,b) in roster.items() if b>=3}
    pos_groups = {roster[k][0] for k in pos_cases}
    found = {}
    out = {}
    for arm, a in data.items():
        alerts = set()
        for y in YEARS:
            keys = [k for k in a if a[k][1]==y]
            alerts.update(sorted(keys,key=lambda k:(-a[k][3], k))[:math.ceil(len(keys)/10)])
        considered = {roster[k][0] for k in alerts}
        direct = {roster[k][0] for k in alerts & pos_cases}
        all_found = {g for g in pos_groups if all(k in alerts for k in pos_cases if roster[k][0]==g)}
        found[arm] = (direct, considered & pos_groups)
        out[arm] = dict(alerts=len(alerts), positive_declarations=len(alerts & pos_cases),
            alerted_episodes=len(considered), positive_episode_any_member=len(considered & pos_groups),
            positive_episode_positive_member=len(direct), positive_episode_all_positive_members=len(all_found),
            negative_episode_alerts=len(considered - pos_groups),
            negative_declaration_alerts_in_positive_episodes=sum(roster[k][0] in pos_groups for k in alerts-pos_cases))
    pairs = {arm:{"direct_72_only":len(found[ARMS[-1]][0]-found[arm][0]),
                  "direct_earlier_only":len(found[arm][0]-found[ARMS[-1]][0]),
                  "any_member_72_only":len(found[ARMS[-1]][1]-found[arm][1]),
                  "any_member_earlier_only":len(found[arm][1]-found[ARMS[-1]][1])} for arm in ARMS[:-1]}
    return dict(declarations=len(roster), episodes=len(groups), positive_declarations=len(pos_cases),
        positive_episodes=len(pos_groups), arms=out, overlaps=pairs)

if __name__ == "__main__":
    print(json.dumps(evaluate(pathlib.Path(sys.argv[1])), indent=2))
