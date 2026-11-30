"""Independent truth-vector enumeration, with no import of the scorer."""
from fractions import Fraction
from itertools import product
from pathlib import Path
from sys import argv
from math import prod
import json

Q=Fraction
nominal=tuple(Q(x,100) for x in [95,72,53,37,18,8])
truths={"nominal":(nominal,Q(9,10)), "degraded_check":(nominal,Q(13,20)),
        "overconfident_notices":(tuple(Q(x,100) for x in [80,57,38,22,3,0]),Q(9,10))}

def choice(p, signal=None):
    if signal is not None:
        likelihood = Q(9,10) if signal else Q(1,10)
        posterior = p*likelihood/(p*likelihood+(1-p)*(1-likelihood))
    else:
        posterior=p
    return int(3*(1-posterior) < posterior)

def enumerate_round(triple, q, true, selected):
    false=miss=mass=Q(0)
    for state in product((0,1), repeat=3):
        base=prod(true[j] if s else 1-true[j] for j,s in zip(triple,state))
        signals=(None,) if selected is None else (0,1)
        for sign in signals:
            likelihood=1 if sign is None else q if sign==state[triple.index(selected)] else 1-q
            weight=base*likelihood
            actions=[choice(nominal[j], sign if j==selected else None) for j in triple]
            false+=weight*sum(d==1 and y==0 for d,y in zip(actions,state))
            miss+=weight*sum(d==0 and y==1 for d,y in zip(actions,state))
            mass+=weight
    assert mass==1
    return false,miss

obj=json.loads(Path(argv[1]).read_bytes())
keys=set()
groups={}
wedges={"no_check","expected_value","oldest","random"}
triples={(i,j,k) for i in range(6) for j in range(i+1,6) for k in range(j+1,6)}
for row in obj["ledger"]:
    triple=tuple(row["triple"])
    regime,arm=row["regime"],row["arm"]
    assert triple in triples and arm in wedges and regime in truths
    ident=regime,arm,triple
    assert ident not in keys
    keys.add(ident)
    if arm=="expected_value":
        options=[]
        for j in triple:
            a,b=enumerate_round(triple,Q(9,10),nominal,j)
            options.append((3*a+b,j))
        options.sort()
        selections=[(options[0][1],Q(1))]
    elif arm=="random":selections=[(j,Q(1,3)) for j in triple]
    elif arm=="oldest":selections=[(triple[-1],Q(1))]
    else:selections=[(None,Q(1))]
    assert selections==[(j,Q(w)) for j,w in row["selection"]]
    p,q=truths[regime]
    pair=[(w,enumerate_round(triple,q,p,j)) for j,w in selections]
    false,miss=[sum(w*v[k] for w,v in pair) for k in range(2)]
    checks=Q(arm!="no_check")
    expected=(false,miss,3*false+miss,checks)
    assert expected==tuple(Q(row[k]) for k in ("false","missed","loss","checks"))
    if regime=="nominal" and arm=="expected_value":
        assert expected[2] <= sum(v*w for v,w in zip((3,1),enumerate_round(triple,q,p,None)))
    groups.setdefault((regime,arm),[]).append(expected)
assert keys=={(r,a,t) for r in truths for a in wedges for t in triples}
for (r,a),rows in groups.items():
    for i,k in enumerate(("false","missed","loss","checks")):
        assert sum(row[i] for row in rows)/20==Q(obj["summary"][r][a][k])
print(json.dumps({"independent_joint_rows_verified":len(keys),"round_types":20,"eval_regimes":3,"arms":4,
                  "exact_fraction_equality":True,"oracle_loss_by_design":"0"},sort_keys=True))
