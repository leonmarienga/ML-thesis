"""Independent enumeration in integer yield units; never imports the policy or scorer."""
import itertools as it, json, hashlib, gzip
from pathlib import Path
from fractions import Fraction as F
import sys
from collections import Counter

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent

def signature(cards, tier):
    remaining=8
    out={}
    for c in cards:
        x,y=c["need"]; u,v=c[tier]; a,b=c["route"]
        # product may include infeasible points; filter independently from scorer.
        q,r=min(((q,r) for q,r in it.product(range(x+1),range(y+1))
                if q<=a and r<=b and q+r<=min(remaining,c["handling"])),
                key=lambda t:(-min(t[0]*u*y,t[1]*v*x),
                              -t[0]*u-t[1]*v,sum(t),t))
        out[c["name"]]=(remaining,(q,r))
        remaining-=q+r
    return out

def check(card_name, receipt_name):
    data=(root/card_name).read_bytes()
    cards=json.loads(data)
    got=json.loads(gzip.decompress((root/receipt_name).read_bytes()))
    paths=list(it.product(["lower","point","upper"],repeat=3))+[("stress","point","point")]
    assert got["scope"]=="fictional-only" and got["cards_sha256"]==hashlib.sha256(data).hexdigest()
    traces={m:signature(cards,k) for m,k in [("point","point"),("interval","lower")]}
    assert [(tuple(x["path"]),x["policy"]) for x in got["receipts"]]==list(it.product(paths,traces))
    totals={}
    for row in got["receipts"]:
        floors,delivered=[],[]
        for c,t,z in zip(cards,row["path"],row["ledger"],strict=True):
            before,(q,r)=traces[row["policy"]][c["name"]]
            u,v=(0,10000) if t=="stress" else c[t]
            x,y=c["need"]
            primary=min(F(q*u,10000*x),F(r*v,10000*y))
            secondary=F(q*u+r*v,10000)
            assert z==dict(packet=c["name"],stock_before=before,stock_after=before-q-r,
                           sent=[q,r],realized_arrival_bp=[u,v],feasible=True,status="submitted",
                           primary=[primary.numerator,primary.denominator],
                           weighted_delivered=[secondary.numerator,secondary.denominator],reasons=[])
            floors.append(primary); delivered.append(secondary)
        totals[tuple(row["path"]),row["policy"]]=(sum(floors)/3,sum(delivered))
    def diff(path,j):
        return totals[path,"interval"][j]-totals[path,"point"][j]
    def stat(j):
        ds=[diff(p,j) for p in paths[:-1]]
        return dict(directions=dict(Counter(str((d>0)-(d<0)) for d in ds)),
                    extrema=[str(min(ds)),str(max(ds))],stress=str(diff(paths[-1],j)))
    return dict(rows=3*len(got["receipts"]),traces=traces,minimum=stat(0),delivery=stat(1))

print(json.dumps(dict(null=check("cards-null.json","NULL-RECEIPT.json.gz"),
                      contrast=check("cards.json","RECEIPT.json.gz")),indent=2,sort_keys=True))
