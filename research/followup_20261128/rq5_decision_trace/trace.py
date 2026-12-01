#!/usr/bin/env python3
"""Replay a fictional, arm-isolated decision trace; never collects input or dispatches."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
COMMON = HERE.parent / ("rq5_common_score" if HERE.name == "rq5_decision_trace" else "rq5-common-score")
PINS = {
    "score_dispatch.py": "e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f",
    "dp_comparator.py": "ffa7e1cf6e698c9568878c557af6fcb99b372bcff1ce594f6a4778897eb1ece0",
}
ARMS = ("unaided", "automated", "assisted")
PHASES = {"unaided":2,"automated":3,"assisted":5}
REASON = "PRIORITIZE_FICTIONAL_SHELTER"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def stable(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def clock(t):
    require(type(t) is str and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", t),
            "Use exact second-resolution UTC/Z timestamps")
    return datetime.fromisoformat(t[:-1] + "+00:00")


def dependencies(root):
    from types import ModuleType

    # Authenticate both source byte sequences before executing either; execute those same bytes.
    code = {}
    root = root.resolve(strict=True)
    for name, digest in PINS.items():
        source = root / name
        require(not source.is_symlink() and source.is_file(), f"Required regular source: {name}")
        data = source.read_bytes()
        require(sha256(data).hexdigest() == digest, f"Unrecognized dependency hash: {name}")
        code[name] = compile(data, str(source), "exec")
    for name, bytecode in code.items():
        module = ModuleType(name.removesuffix(".py"))
        sys.modules[module.__name__] = module
        exec(bytecode, module.__dict__)
    return sys.modules["score_dispatch"], sys.modules["dp_comparator"]


def snapshot(fixture):
    require(type(fixture) is dict and set(fixture) == {"scenario","cutoff_utc","commodity","zones",
                                                       "fictional_priority","evidence","scripts"},
            "Invalid fictional fixture fields")
    require(type(fixture["scenario"]) is str and fixture["scenario"].startswith("FICTIONAL-"),
            "Only a fictional scenario is allowed")
    require(fixture["zones"] == ["East bank", "Shelter hill", "Island"], "Unexpected fictional zones")
    limit = clock(fixture["cutoff_utc"])
    granted, excluded, ids = {}, [], set()
    keys = {"case", *(f"route:{i}" for i in range(len(fixture["zones"])))}
    all_rows = []
    for row in fixture["evidence"]:
        require(type(row) is dict and set(row) == {"id","scope","available_utc","status","value"}, "Invalid evidence row")
        require(row["id"] not in ids and row["scope"] in keys, "Duplicate evidence key or unknown scope")
        ids.add(row["id"])
        if row["available_utc"] is None:
            reason = "availability_unverified"
            t = None
        else:
            t = clock(row["available_utc"])
            if t > limit:
                reason = "after_cutoff"
            elif row["status"] != "verified_fictional":
                reason = "not_verified_as_state"
            else:
                reason = None
        if reason:
            excluded.append({k:row[k] for k in ("id","scope","available_utc","status")} | {"excluded_because":reason})
        else:
            all_rows.append((t,row))
    for t,row in sorted(all_rows,key=lambda u:(u[0],u[1]["scope"],u[1]["id"])):
        prior = granted.get(row["scope"])
        require(prior is None or t > clock(prior["available_utc"]), "Ambiguous same-clock verified evidence for a scope")
        if prior:
            excluded.append({k:prior[k] for k in ("id","scope","available_utc","status")} | {"excluded_because":"superseded"})
        granted[row["scope"]] = row
    require(set(granted) == keys, "Missing timely verified evidence; no dispatch trace generated")
    case = granted["case"]["value"] | {"route":[granted[f"route:{i}"]["value"] for i in range(len(fixture["zones"]))]}
    brief = {k:fixture[k] for k in ("scenario","cutoff_utc","commodity","zones","fictional_priority")}
    evidence = {"case_input":case, "sources":[granted[k] for k in sorted(granted)],**brief}
    return evidence, sorted(excluded,key=lambda r:r["id"])


def dispatch(shipments):
    return {"state":"submitted","shipments":shipments}


def produce(fixture, arm, scorer, optimizer, through=None):
    require(arm in ARMS, "Unknown arm")
    evidence, excluded = snapshot(fixture)
    case = scorer.Case.from_dict(evidence["case_input"])
    event = [{"type":"evidence_locked","evidence":evidence,"evidence_sha256":sha256(stable(evidence)).hexdigest()}]
    def envelope():
        return {"scenario":fixture["scenario"],"arm":arm,"participants":0,"synthetic_only":True,"events":event,
                "review_only_excluded_evidence":excluded}

    require(through is None or 1 <= through <= PHASES[arm], "Phase count out of range")
    if through == 1:
        return envelope()
    scripts = fixture["scripts"]
    require(set(scripts) == {"unaided","assisted"}, "Unknown scripted arm")
    if arm == "unaided":
        selected = dispatch(scripts[arm]["selected"])
        provenance = "scripted_unaided_selection"
        # Deliberately never asks for or generates a recommendation in this arm.
    else:
        if arm == "assisted":
            initial = dispatch(scripts[arm]["initial"])
            require(scorer.score(case,initial)["feasible"] is True, "Scripted initial action invalid")
            event.append({"type":"scripted_initial_commitment","submission":initial})
            if through == 2:
                return envelope()
        recommendation = optimizer.solve(case)
        event.append({"type":"optimizer_recommendation","optimizer":"bounded exact zone-factorized comparator",
                      "dependency_sha256":PINS["dp_comparator.py"],"submission":recommendation["submission"]})
        if through is not None and len(event) == through:
            return envelope()
        if arm == "automated":
            selected = recommendation["submission"]
            provenance = "optimizer_only"
        else:
            selected = dispatch(scripts[arm]["selected"])
            require(scripts[arm]["override_reason"] == REASON and selected != recommendation["submission"],
                    "The fictional override needs a valid coded reason and a different plan")
            event.append({"type":"scripted_override","reason_code":REASON,
                          "reason":"Send one more kit to the designated fictional shelter priority zone instead of East bank.",
                          "not_evidence_update":True})
            if through == 4:
                return envelope()
            provenance = "scripted_assisted_override"
    result = scorer.score(case,selected)
    event.append({"type":"selected_dispatch","source":provenance,"submission":selected,"score":result,
                  "score_note":"Minimum coverage uses all positive-demand zones, including fictional Island closure."})
    return envelope()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--arm",choices=ARMS,default="assisted")
    p.add_argument("--through",type=int,help="show only the first N phases")
    p.add_argument("--review-exclusions",action="store_true",help="include audit-only metadata after all phases")
    p.add_argument("--dependencies",type=Path,default=COMMON,help="folder of exact pinned scorer and comparator sources")
    a = p.parse_args()
    scorer,optimizer = dependencies(a.dependencies)
    fixture = json.loads((HERE/"fixture.json").read_bytes())
    require(not a.review_exclusions or a.through is None, "Review exclusions require full arm replay")
    trace = produce(fixture,a.arm,scorer,optimizer,a.through)
    if not a.review_exclusions:
        del trace["review_only_excluded_evidence"]
    print(json.dumps(trace,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError,KeyError,TypeError,ValueError) as exc:
        print(f"TRACE FAILED: {exc}",file=sys.stderr)
        sys.exit(1)
