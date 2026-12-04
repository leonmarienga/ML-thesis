"""Embed only sealed fictional outputs from the common evaluator into an offline page."""
from hashlib import sha1, sha256
import json
from pathlib import Path
import sys

from arm_replay import DEFINITIONS, FIXTURE, replay

PIN={
    "score_dispatch.py":"473dd01760a5d1dc8f5ea433461aa82081f9a2ea",
    "arm_replay.py":"dd8c7ce24847bd30d7c0781234b192b58bdefa3e",
    "example_receipt.json":"ac5bc0ed73afbebd99b125e7652ea5eef45a858a",
}
SCENARIOS={
    "baseline":("Baseline: send 2 west, 2 east",(2,2)),
    "hold":("Hold all stock in RED",(0,0)),
    "spread":("Send 1 west, 1 east",(1,1)),
    "empty":("Send all stock: 4 west, 2 east",(4,2)),
}

def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True)

def assemble(folder):
    for name,want in PIN.items():
        b=(folder/name).read_bytes()
        if sha1(f"blob {len(b)}\0".encode()+b).hexdigest()!=want:
            raise ValueError("upstream fixture changed: "+name)
    baseline=replay()
    if baseline!=json.loads((folder/"example_receipt.json").read_text()):
        raise ValueError("baseline is not the sealed replay")
    result={}
    for code,(label,plan) in SCENARIOS.items():
        fixture=dict(FIXTURE)
        fixture["hybrid"]=(("draft","advice","final",plan),)+fixture["hybrid"][1:]
        r=replay(fixture)
        if any(r["regimes"][i]!=baseline["regimes"][i] for i in ("unaided","independent_ai")):
            raise ValueError("nonhybrid state was changed")
        result[code]={"label":label,"events":r["regimes"]}
    return dict(purpose="fictional tabletop demonstration; no dispatch or participant input",
        upstream_commit="0c0be14af82bc01d12db47c58181e15c50c8af73",
        packets=[dict(name=name,need=x["need"][0],route=x["route"],handling=x["handling"],
            arrival_bp=x["arrival_bp"][0]) for name,x in DEFINITIONS],scenarios=result)

if __name__=="__main__":
    folder=Path(__file__).resolve().parent
    plain=canonical(assemble(folder))
    html=(folder/"viewer.template.html").read_text()
    if html.count("@@FIXTURE@@")!=1:
        raise ValueError("fixture placeholder changed")
    final=html.replace("@@FIXTURE@@",plain.replace("<","\\u003c"))
    Path(sys.argv[1]).write_text(final,encoding="utf-8")
    Path(sys.argv[2]).write_text(plain+"\n",encoding="utf-8")
    print(sha256(final.encode()).hexdigest())
