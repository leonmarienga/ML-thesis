"""Independently check exact patch, preserved Pandoc structure and receipt anchors."""
from collections import Counter
from datetime import datetime
from decimal import Decimal
from fractions import Fraction
from hashlib import sha1, sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import json
import subprocess
import re
import sys

def need(ok, title):
    if not ok:
        raise ValueError(title)

def document(p):
    return json.loads(subprocess.run(["pandoc","-f","markdown","-t","json",str(p)],
                                     capture_output=True,check=True).stdout)

def walk(x):
    if isinstance(x,list):
        for v in x:
            yield from walk(v)
    elif isinstance(x,dict):
        if "t" in x:
            yield x
        yield from walk(x.get("c",[]))

def plain(b):
    return " ".join(x["c"] for x in walk(b) if x["t"]=="Str")

def main(parent, target, patch, src, ep):
    a,b=parent.read_bytes(),target.read_bytes()
    # The independent rebuild uses a unified patch, not the insertion generator.
    with TemporaryDirectory() as tmp:
        q=Path(tmp)/"Manuscript_Source.md"; q.write_bytes(a)
        subprocess.run(["patch","--batch","--fuzz=0","--no-backup-if-mismatch","-i",str(patch.resolve()),q.name],
                       cwd=tmp,check=True,capture_output=True)
        need(q.read_bytes()==b,"Zero-fuzz patch does not reproduce the source")
        subprocess.run(["patch","--batch","--fuzz=0","--reverse","--no-backup-if-mismatch","-i",str(patch.resolve()),q.name],
                       cwd=tmp,check=True,capture_output=True)
        need(q.read_bytes()==a,"Patch fails to reverse exactly")

    before,after=map(document,(parent,target))
    need(before["meta"]==after["meta"],"Pandoc metadata changed")
    prev=before["blocks"]; cur=after["blocks"]; i=0; delta=Counter()
    for x in cur:
        if i<len(prev) and x==prev[i]:
            i+=1
        elif i<len(prev) and x["t"]=="Para" and "Evidence thresholds revision" in plain(x):
            need("Decision-unit and admission revision" in plain(prev[i]),"Wrong cover block")
            delta["cover_revision"]+=1; i+=1
        elif i<len(prev) and x["t"]=="BulletList" and any("T24." in plain(y) for y in x["c"]):
            need(prev[i]["t"]=="BulletList" and [y for y in x["c"] if "T24." not in plain(y)]==prev[i]["c"],"Table inventory changed")
            delta["table_inventory_new_item"]+=1; i+=1
        else:
            delta["added_"+x["t"]]+=1
    need(i==len(prev)==530 and delta["cover_revision"]==delta["table_inventory_new_item"]==1,"Prior blocks changed")
    need(delta["added_Header"]==3 and delta["added_Table"]==1 and set(delta)=={
        "cover_revision","table_inventory_new_item","added_Header","added_Table","added_Para"},"Unexpected additions")
    old=Counter(x["t"] for x in walk(prev)); new=Counter(x["t"] for x in walk(cur))
    need(all(old[k]==new[k] for k in ("Image","Figure","Math")),"Figure or mathematical object lost")
    old_ch=[plain(b) for b in prev if b["t"]=="Header" and plain(b).startswith("Chapter ")]
    new_ch=[plain(b) for b in cur if b["t"]=="Header" and plain(b).startswith("Chapter ")]
    need(len(old_ch)==6 and old_ch==new_ch,"Six-chapter scaffold changed")

    evidence={}
    with src.open(encoding="utf-8") as f:
        for r in csv.DictReader(f,delimiter="\t"):
            blob=(ep/r["artifact"]).read_bytes()
            need(sha1(f"blob {len(blob)}\0".encode()+blob).hexdigest()==r["git_blob"],"Evidence pin changed")
            evidence[r["artifact"]]=json.loads(blob) if r["artifact"].endswith(".json") else list(
                csv.DictReader(blob.decode().splitlines(),delimiter="\t"))
    need(len(evidence)==7,"Unexpected evidence roster")
    v=evidence["vintage.json"]; g=evidence["guard.json"]; oi=evidence["oig.json"]
    clock={r["kind"]:datetime.fromisoformat(r["utc"].replace("Z","+00:00")) for r in evidence["clocks.tsv"]}
    issue,obs,graph=[clock[k] for k in ("nws_issue","obs_label","graph_created")]
    need((issue.strftime("%H:%M"),obs.strftime("%H:%M"),graph.strftime("%H:%M"))==("07:55","09:45","10:46"),"Montpelier clocks")
    need((obs-issue).total_seconds()==6600,"Wrong observation clock offset")
    need((v["source_keys"],v["label_comparisons"],v["compatible_labels"],g["authenticAdmissions"])==(4,5,3,0),"Vintage coverage")
    need([(x["time"][11:16],x["printed"],x["archived"]) for x in v["rows"] if not x["matched"]]==
        [("09:45","20.58","20.65"),("13:45","21.2","21.07")],"Archive edition discrepancies")
    need((oi["body_total"],oi["state_request_rows_in_body"],oi["federal_operation_count_in_body"],
          oi["distinct_state_type_date_agency_keys"],oi["rows_lost_under_metadata_deduplication"],
          oi["admitted_funding_labels"])==(438,97,341,78,19,0),"Katrina scope anchors")
    f=evidence["funding.json"]
    need(f["ledger_rows"]==4888 and all(f[k]["exact_prediction_bytes"] and
        f[k]["exact_summary_bytes_after_version_only_normalization"] for k in ("archived_libraries","documented_libraries")),"Funding replay")
    c=evidence["commodity.json"]
    need((c["plans"],c["scenarios"],c["ledger_rows"])==(2487,19,47253),"Commodity roster")
    need(c["summary"]["aggregate"]["fungible_balanced"]=={"min_zone":4,"total":12},"Fungible scoring")
    def goals(x):
        return tuple(c["summary"][x]["exact"][k]["guarantee_units"] for k in ("total","min_zone"))
    need([goals(x) for x in ["aggregate"]+[f"zone1_a_{i}" for i in range(5)]]==[(8,2),(10,3),(8,2),(8,2),(8,2),(10,3)],"Commodity guarantee table")
    z={(r["deployment"],r["calibration_positive_proxy_count"],r["policy"]):r for r in evidence["proxy.json"]}
    labels=["Accurate, 10%","Accurate, 50%","Noisy, 10%","Same noisy proxy, 50%","Degraded proxy, 50%"]
    modes=["exact_same","exact_shift","noisy_same","noisy_shift","noisy_degraded"]
    t=b.decode("utf-8")
    def pct(s):
        x=Fraction(s)
        return f"{100*Decimal(x.numerator)/Decimal(x.denominator):.2f}%"
    for label,mode in zip(labels,modes):
        stats=[pct(z[mode,9,p][k]["coverage_given_issued"]) for p in ("pool","stratify") for k in ("all_episodes","severe_episodes")]
        need("| "+" | ".join([label,*stats])+" |" in t,"T24 number mismatch")
    sparse=z["exact_shift",4,"stratify"]
    need(tuple(sparse["all_episodes"][k] for k in ("issuance","coverage_given_issued","issued_and_covered"))==("1/2","9/10","9/20")
         and sparse["severe_episodes"]["issuance"]=="0","Sparse proxy denominator")
    fallback=z["exact_shift",4,"fallback"]
    need((fallback["all_episodes"]["coverage_given_issued"],fallback["severe_episodes"]["coverage_given_issued"])==("3/4","3/5"),"Fallback coverage")
    for needle in ("830 correct classifications in 912 cases (91.01%)","143 reserved FY2025 outcomes remain unopened",
                   "No human-only versus AI-only versus hybrid effect was measured","97 state-request entries","341 in support",
                   "110 minutes","47,253 plan–mix scores","4,888 archived predictions","no severe episode received a finite bound"):
        need(needle in t,"Required literal guard missing: "+needle)
    print(json.dumps({"parent_sha256":sha256(a).hexdigest(),"revision_sha256":sha256(b).hexdigest(),
                      "base_blocks_preserved_or_explicit_metadata_updated":i,"structure_delta":dict(delta),
                      "total_tables":new["Table"],"figures":new["Figure"],"pandoc_math_nodes":new["Math"],
                      "pinned_source_receipts":len(evidence),"exact_reversible_zero_fuzz_patch":True,"table_t24_cells_checked":20,
                      "chapters":len(new_ch)},sort_keys=True,indent=2))

if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
