"""Offline clean review of a pinned funding manuscript, predictions and result receipts."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import platform
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from statistics import fmean

MANUSCRIPT = Path("research/followup_20261128/manuscript_integrated_arrival/edition")
FUNDING = Path("research/funding_rl")
SOURCE_SHA = "078369bddb98879ea271579a22f49ec4c2d8342f991b1d9d116c3ad68b128447"
ARTIFACT_COMMIT = "70251840d013e727eade37baab91e3709b714928"


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def hashfile(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def call(f, entry, *args):
    r=subprocess.run([sys.executable,"-I","-S",str(f/entry),*map(str,args)],capture_output=True,text=True)
    need(r.returncode==0, f"{entry}: {r.stderr.strip()}")
    return json.loads(r.stdout)


def doc(p):
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix==".gz" else p.read_bytes())


def anchor(p):
    rows=defaultdict(dict)
    obs={}
    with p.open(newline="") as f:
        for r in csv.DictReader(f):
            key=(int(r["fyDeclared"]),int(r["disasterNumber"]),r["event_group"])
            need(2019<=key[0]<=2024,"Anchor outside permitted years")
            y=float(r["target"])
            need(key not in rows[r["variant"]] and (key not in obs or obs[key]==y),"Anchor row mismatch")
            obs[key]=y
            rows[r["variant"]][key]=abs(y-float(r["amount_usd"]))
    need(len(rows)==5 and len(obs)==376 and len({k[2] for k in obs})==325,"Anchor roster")
    need(all(set(r)==set(obs) for r in rows.values()) and sum(y>=5e7 for y in obs.values())==13,"Anchor arms/tail")
    return {name:fmean(v.values()) for name,v in rows.items()}


def verify(root):
    f=(root/FUNDING).resolve(); ed=(root/MANUSCRIPT).resolve()
    book=ed/"THESIS_RESEARCH_FUNDING_EDITION.md"
    catalog=f/"funding_review_artifact_sha256.json"
    need(hashfile(catalog)=="cfae5aebeb950cb3c4cd445b4fecd38b6b40dc707b2c542472e6703274e1d4ae","Artifact catalog pin")
    catalog=doc(catalog)
    files=catalog["sha256_by_path"]
    need(catalog["artifact_commit"]==ARTIFACT_COMMIT and len(files)==56,"Artifact catalog inventory")
    for name,want in files.items():
        item=(root/name).resolve()
        need(root in item.parents and item.is_file() and hashfile(item)==want,"Artifact digest: "+name)
    m=doc(f/"funding_manuscript_manifest.json")
    need(hashfile(book)==SOURCE_SHA==m["output_sha256"],"Manuscript source pin")
    text=book.read_text()
    need(re.findall(r"^## Chapter (\d)",text,re.M)==list("123456") and
         re.findall(r"^## Appendix ([A-Z])",text,re.M)==list("ABCDEFGHI"),"Unexpected sections")
    relative={x.split("#",1)[0] for x in re.findall(r"\]\((?!https?://|#)([^)]+)\)",text)}
    need(len(relative)==33,"Relative dependency inventory changed")
    for x in sorted(relative):
        p=(ed/x).resolve()
        need(root in p.parents and p.is_file() and p.stat().st_size>0,"Missing or unsafe dependency: "+x)
    with tempfile.TemporaryDirectory() as t:
        out=Path(t)/"rebuild"
        args=[sys.executable,"-I","-O",str(f/"integrate_funding_manuscript.py"),
              str(ed/"THESIS_PHYSICAL_ALLOCATION_FOLLOWUP.md"),
              str(f/"THESIS_FUNDING_RL_ADDENDUM.md"),str(out)]
        subprocess.run(args,check=True,capture_output=True)
        need(hashfile(out/book.name)==SOURCE_SHA,"Source rebuild differs")
        need(hashfile(out/"funding_manuscript_manifest.json")==hashfile(f/"funding_manuscript_manifest.json"),"Rebuild receipt differs")
    evidence={}
    evidence["static"]=call(f,"verify_static.py",f/"static_results.json.gz",f/"static_predictions.csv.gz")
    evidence["band_count"]=call(f,"verify_band_count.py",f/"band_predictions.csv.gz",f/"band_results.json.gz")
    for k,entry,ledger,receipt in [
      ("screen","verify_screen.py","screen_scores.csv","screen_results.json"),
      ("reward_action","verify_reward_action.py","reward_actions.csv","reward_actions.json"),
      ("physical","verify_physical_controller.py","physical_controller.csv","physical_controller.json")]:
        with tempfile.TemporaryDirectory() as t:
            tmp=Path(t)
            for n in (ledger,receipt):
                z=f/(n+".gz")
                raw=gzip.decompress(z.read_bytes()) if z.is_file() else (f/n).read_bytes()
                (tmp/n).write_bytes(raw)
            evidence[k]=call(f,entry,tmp)
    original=anchor(f/"predictions.csv")
    om=doc(f/"baseline_metrics.json")
    for k,v in original.items():
        need(math.isclose(v,om["metrics"][k]["all"]["all"]["mae"],abs_tol=1e-5),"Original amount mismatch")
    pair=("forward_hurdle_and_band_specialists","oracle_forward_band_specialists")
    million=lambda x:f"${x/1e6:.3f}M"
    band=doc(f/"band_results.json.gz")["metrics"]
    amounts=[million(band[k]["overall"]["mae"]) for k in ("fixed3","fixed4","fixed6","fixed8","quantile6","global_hurdle")]
    screens=doc(f/"screen_results.json")["results"]["10"]
    sc=next(iter(screens.values()))
    need(all(tuple(v[x] for x in ("alerts","tp","fp","fn"))==(sc["alerts"],sc["tp"],sc["fp"],sc["fn"])
             for v in screens.values()),"Primary screening summaries differ")
    rewards=doc(f/"reward_actions.json.gz")["primary"]
    worse=sum(x["sampled_minus_full"]>0 for x in rewards.values())
    nonzero=sum(x["bound"][0]>0 for x in rewards.values())
    phys=doc(f/"physical_controller.json.gz")["primary"]["values_minus_flags_uncorrected"]
    signed=lambda x:("−" if x<0 else "+")+f"${abs(x):,.0f}"
    t19=text.split("**Table T19.**",1)[1].split("### Physical observations",1)[0]
    values=[*(million(original[k]) for k in pair),*amounts,
            f'{sc["alerts"]} reviews', f'{sc["tp"]} of {sc["positives"]}',f'{sc["fp"]} false alerts',
            "six matched primary" if worse==6 else f"{worse} matched primary",
            "five adjusted" if nonzero==5 else f"{nonzero} adjusted",signed(phys["delta_mae"]),
            *(signed(x) for x in phys["interval"])]
    need(all(x in t19 for x in values),"Table T19 claim mismatch: "+str([x for x in values if x not in t19]))
    return {"artifact_commit":ARTIFACT_COMMIT,"source_sha256":SOURCE_SHA,
            "verifier_python":platform.python_version(),"chapters":6,"appendices":9,
            "relative_dependencies":len(relative),"artifact_hashes_verified":len(files),"original_prediction_rows":len(original)*376,
            "t19_claim_fragments_verified":len(values),"study_recomputations":evidence,
            "scope":"Offline document rebuild and fixed-ledger arithmetic only; no model fitting, user study, or institutional release."}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path)
    o=p.parse_args()
    print(json.dumps(verify(o.root.resolve()),indent=2,sort_keys=True))
