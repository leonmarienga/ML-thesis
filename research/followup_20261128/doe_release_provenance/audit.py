#!/usr/bin/env python3
"""Only Wayback index metadata; never fetch the snapshot or report body."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import urlopen

KEY = "https://archive.org/wayback/available"
I = "e7d7e3b814567ef4d494d13f8f1a6154c02613e15ffaf162af37e3c9ddbc3a16"
G = "d4758b0e75eb47ac8984b42fb06d4be69dbd763b93ba479a9d3f2679e41b9746"

def checked(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Immutable input mismatch: {path.name}")
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def plan(index, geog):
    matched = {}
    for row in index:
        name = re.sub(r"^(hurricane|tropical-storm)-", "", row["event"]).removesuffix("-situation-reports").title()
        matched.setdefault(name, set())
        if row["edition_number"] == "1":
            matched[name].add(row["report_url"])
    dates = {}
    for row in geog:
        parsed = datetime.fromisoformat(row["research_cutoff_utc"]).astimezone(timezone.utc)
        dates.setdefault(row["event"], {})[int(row["lead_hours"])] = parsed.strftime("%Y%m%d%H%M%S")
    if set(matched) != set(dates) or any(set(v) != {24, 48, 72} for v in dates.values()):
        raise ValueError("Events or cutoffs do not match")
    return [(name, url, dates[name]) for name in sorted(matched) for url in sorted(matched[name]) or [""]]

def fetch(task):
    name, url, dates = task
    if not url:
        return {"response": None, "request": "", "error": ""}
    request = KEY + "?" + urlencode({"url": url, "timestamp": dates[72]})
    try:
        with urlopen(request, timeout=25) as api:
            body = api.read(64001)
            if len(body) > 64000:
                raise ValueError("Response exceeds bound")
            return {"response": json.loads(body), "request": request, "error": ""}
    except (OSError, ValueError) as exc:
        return {"response": None, "request": request, "error": f"{type(exc).__name__}: {exc}"}

def outcome(task, record):
    name, url, dates = task
    out = {"event": name, "url": url, **{f"cutoff_{k}h_utc": v for k,v in sorted(dates.items())},
           "capture_utc": "", "capture_url": "", "capture_original_exact": "",
           "candidate_24h": 0, "candidate_48h": 0, "candidate_72h": 0, "strict_admitted": 0,
           "lookup_class": "", "error": record["error"]}
    data = record["response"]
    status = "unparseable_or_mismatched_echo"
    if not url:
        status = "no_number_1_indexed"
    elif record["error"]:
        status = "lookup_error"
    elif isinstance(data, dict) and data.get("url") == url and data.get("timestamp") == dates[72]:
        snapshots = data.get("archived_snapshots")
        if snapshots == {}:
            status = "no_snapshot_returned"
        elif isinstance(snapshots, dict) and isinstance(snapshots.get("closest"),dict):
            capture = snapshots["closest"]
            stamp = capture.get("timestamp", "")
            replay_url = capture.get("url", "")
            match = re.fullmatch(r"https?://web\.archive\.org/web/([0-9]{14})/(https?://.+)",replay_url) if isinstance(replay_url,str) else None
            try:
                normalized = datetime.strptime(stamp, "%Y%m%d%H%M%S").strftime("%Y%m%d%H%M%S") if re.fullmatch(r"[0-9]{14}",stamp) else ""
            except (TypeError,ValueError):
                normalized = ""
            status = "snapshot_identifier_unresolved"
            out.update(capture_utc=normalized,capture_url=replay_url,capture_original_exact="no")
            if (normalized and match and match[1]==normalized and match[2]==url
                    and capture.get("available") is True and capture.get("status")=="200"):
                out["capture_original_exact"] = "yes"
                for lead, cutoff in dates.items():
                    out[f"candidate_{lead}h"] = int(stamp <= cutoff)
                status = "capture_candidate" if out["candidate_72h"] else "capture_after_latest_cutoff"
    out["lookup_class"] = status
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("index",type=Path)
    p.add_argument("geography",type=Path)
    p.add_argument("ledger",type=Path)
    p.add_argument("table",type=Path)
    p.add_argument("--acquire",action="store_true")
    a=p.parse_args()
    tasks=plan(checked(a.index,I),checked(a.geography,G))
    if a.acquire:
        if a.ledger.exists():
            p.error("Refusing to overwrite the source JSONL")
        with ThreadPoolExecutor(max_workers=4) as pool:
            records=list(pool.map(fetch,tasks))
        with a.ledger.open("w",encoding="utf-8") as handle:
            for task,record in zip(tasks,records,strict=True):
                handle.write(json.dumps({"event":task[0],"url":task[1],**record},sort_keys=True)+"\n")
    records=[json.loads(line) for line in a.ledger.read_text(encoding="utf-8").splitlines()]
    results=[]
    for task,record in zip(tasks,records,strict=True):
        if (record["event"],record["url"]) != task[:2]:
            raise ValueError("Ledger identity mismatch")
        results.append(outcome(task,record))
    with a.table.open("w",newline="",encoding="utf-8") as handle:
        w=csv.DictWriter(handle,fieldnames=list(results[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(results)

if __name__=="__main__":
    main()
