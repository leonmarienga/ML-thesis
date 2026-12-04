"""Build the read-only policy explorer from pinned reproduction artifacts."""
import gzip
from hashlib import sha1, sha256
import json
from pathlib import Path
import sys

PIN={
    "cards.json":"37be05d33b21871240f215d7b8e9f84325a3f722",
    "cards-null.json":"649ff644ebaeb8102ba9df65b010e587c5725543",
    "RECEIPT.json.gz":"34c2e4457d428fa3a7abce320d8c9c7e1657e33a",
    "NULL-RECEIPT.json.gz":"d3674393438ca090631abbbb75c6ea2b873acd6d",
}
CHECKPOINT="1283610c7ed0be16c99cacfe21870dc9da510501"

def pinned(folder,name):
    b=(folder/name).read_bytes()
    if sha1(f"blob {len(b)}\0".encode()+b).hexdigest()!=PIN[name]:
        raise ValueError("input differs from pinned blob: "+name)
    return b

def same_or_add(d,k,v):
    if d.setdefault(k,v)!=v:
        raise ValueError("unexpected dependence on other scenario inputs")

def group(folder,cards_name,receipt_name):
    card_bytes=pinned(folder,cards_name)
    source=json.loads(gzip.decompress(pinned(folder,receipt_name)))
    if source["cards_sha256"]!=sha256(card_bytes).hexdigest() or source["scope"]!="fictional-only":
        raise ValueError("source identity mismatch")
    out={x["name"]:dict(planning=x,dispatch={},scoring={}) for x in json.loads(card_bytes)}
    for trace in source["receipts"]:
        key=trace["policy"]
        for tier,z in zip(trace["path"],trace["ledger"],strict=True):
            if tier not in {"lower","point","upper","stress"} or key not in {"point","interval"}:
                raise ValueError("unexpected scenario")
            c=out[z["packet"]]
            if z["status"]!="submitted" or z["feasible"] is not True or z["reasons"]:
                raise ValueError("schema only admits feasible dispatches")
            same_or_add(c["dispatch"],key,dict(sent=z["sent"],before=z["stock_before"],after=z["stock_after"]))
            r=c["scoring"].setdefault(tier,dict(realized=z["realized_arrival_bp"],policies={}))
            if r["realized"]!=z["realized_arrival_bp"]:
                raise ValueError("policies had different realized arrivals")
            same_or_add(r["policies"],key,dict(primary=z["primary"],delivery=z["weighted_delivered"]))
    for packet,c in out.items():
        order=["lower","point","upper"]+(["stress"] if packet=="RED" else [])
        if set(order)!=set(c["scoring"]) or set(c["dispatch"])!={"point","interval"}:
            raise ValueError("incomplete fictional packet")
        c["scoring"]={k:c["scoring"][k] for k in order}
        if any(set(z["policies"])!=set(c["dispatch"]) for z in c["scoring"].values()):
            raise ValueError("incomplete policy scores")
    return out

def main():
    inputs,html,j=map(Path,sys.argv[1:])
    data=dict(scope="fictional-only; no live dispatch or participant data",checkpoint=CHECKPOINT,
        groups={"contrast":group(inputs,"cards.json","RECEIPT.json.gz"),
                "null":group(inputs,"cards-null.json","NULL-RECEIPT.json.gz")})
    plain=json.dumps(data,ensure_ascii=True,separators=(",",":"))
    template=Path(__file__).with_name("viewer.template.html").read_text()
    if template.count("@@FIXTURE@@")!=1:
        raise ValueError("unexpected template")
    html.write_text(template.replace("@@FIXTURE@@",plain.replace("<","\\u003c")),encoding="utf-8")
    j.write_text(plain+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
