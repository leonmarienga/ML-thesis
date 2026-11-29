#!/usr/bin/env python3
"""Compare only the pinned skill-free tabletop score and a single-dispatch slice of Batch 14."""
import ast
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
BASELINE = "b0b6edb229d112dd6d11896a512bf1112414e4f6"
REVIEW = "b346c2a7d467d0b1cce14a3870e55a932c81f94b"
SOURCES = {
    "PROTOCOL.md": (REVIEW, "research/submission_review/tabletop/PROTOCOL.md", "9947d4811ef60723da16ac3bba1bbd9c7673bc43"),
    "dry_run.py": (REVIEW, "research/submission_review/tabletop/dry_run.py", "f9235e40173f8d77bb50f06aec193660c19ea3e1"),
    "thesis_transport_pareto.py": (BASELINE, "analysis/thesis_transport_pareto.py", "6775505be32542eaee0c4fa2c8f4865b39efb0c8"),
    "thesis_service_scenarios.py": (BASELINE, "analysis/thesis_service_scenarios.py", "9f318dd564e0ce0bf4e797c5b06bde4bc03deeba"),
    "thesis_allocation.py": (BASELINE, "analysis/thesis_allocation.py", "cf9239e1b9ef407396861373facd1b7a9df713a6"),
}


def require(c, msg):
    if not c:
        raise ValueError(msg)


def load():
    modules, meta = {}, {}
    for file, (commit, path, blob) in SOURCES.items():
        data = (HERE / "sources" / file).read_bytes()
        require(sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == blob,
                f"Pinned source digest mismatch: {file}")
        meta[file] = dict(commit=commit,path=path,git_blob=blob,sha256=sha256(data).hexdigest())
        if file.endswith(".py"):
            modules[file] = ast.parse(data,filename=path)
    return modules, meta


def assignment(module, *names):
    out = []
    for stmt in module.body:
        if isinstance(stmt,ast.Assign):
            leaves = [leaf.id for left in stmt.targets for leaf in ast.walk(left) if isinstance(leaf,ast.Name)]
            if leaves == list(names):
                out.append(stmt)
    require(len(out) == 1, f"Expected one pinned assignment for {names}")
    return out[0]


def function(module, name):
    return next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name==name)


def exec_nodes(nodes, namespace):
    exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),
                 "<pinned source slice>", "exec", optimize=0),namespace)


def score_methods(modules):
    src, survey, dry = [modules[n] for n in ("thesis_transport_pareto.py","thesis_service_scenarios.py","dry_run.py")]
    toy = {}
    exec_nodes([function(dry,n) for n in ("allocation_failure","score")], toy)
    ns = {"np":np,"dataclass":dataclass,"__name__":"__main__"}
    stage = next(n for n in src.body if isinstance(n,ast.ClassDef) and n.name == "Stage")
    exec_nodes([assignment(survey,"VULNERABILITY"), assignment(src,"CARGO"),assignment(src,"VOLUME"),
                assignment(src,"SERVICES","ZONES"), stage,function(src,"proportional"),function(src,"verify")],ns)
    loop = next(n for n in function(src,"evaluate").body if isinstance(n,ast.For))
    # Keep the exact outcome statements from evaluate(), but supply one dispatch's need and delivery.
    outcome = ast.Module(body=loop.body[-4:-1],type_ignores=[])
    coverage_source = [assignment(outcome,"zone_need","zone_served"),assignment(outcome,"coverage")]
    table = next(n for n in ast.walk(loop) if isinstance(n,ast.Dict) and
                 any(isinstance(k,ast.Constant) and k.value == "least_served" for k in n.keys))
    expr = next(v for k,v in zip(table.keys,table.values) if isinstance(k,ast.Constant) and k.value=="least_served")

    def actual(state, shipped):
        try:
            out = ns["verify"](state,shipped,0.)
        except AssertionError:
            return None, "infeasible(assertion)"
        loc = {"need":state.need,"delivered":out}
        exec(compile(ast.Module(body=coverage_source,type_ignores=[]),"<pinned evaluate zone slice>","exec"),loc)
        try:
            return float(eval(compile(ast.Expression(body=expr),"<pinned least_served expression>","eval"),loc)), "feasible"
        except ValueError:
            return None, "undefined(no positive demand)"

    def state_for(case,q,*,fraction=1.,handling=100.,service=0):
        needs = np.zeros((ns["SERVICES"],ns["ZONES"]))
        needs[service,:len(case["need"])] = case["need"]
        allocations = np.zeros_like(needs)
        allocations[service,:len(q)] = q
        stock = np.zeros(ns["SERVICES"])
        stock[service] = case["stock"]
        route = np.zeros(ns["ZONES"])
        route[:len(case["capacity"])] = case["capacity"]
        return ns["Stage"](needs,stock,route,np.full_like(needs,fraction),handling), allocations

    return toy["score"],actual,state_for


def main():
    modules, inputs = load()
    toy, actual, embed = score_methods(modules)
    cases = {
        "normal": dict(need=[3,2,2],stock=6,capacity=[3,2,2]),
        "delay_capacity_only": dict(need=[3,2,2],stock=7,capacity=[1,2,2]),
        "hard_closure": dict(need=[3,2,2],stock=6,capacity=[0,2,2]),
        "inactive_zero_demand": dict(need=[0,2,2],stock=6,capacity=[0,2,2]),
        "no_stock_positive_need": dict(need=[3,2,2],stock=0,capacity=[3,2,2]),
        "one_active": dict(need=[0,0,2],stock=2,capacity=[0,0,2]),
    }
    counts={}
    for scenario, case in cases.items():
        counters = {"feasible":0,"stock":0,"route":0,"zero_primary_feasible":0}
        for q in product(*(range(n+1) for n in case["need"])):
            tentative = toy(case,{"units":list(q)})
            state, allocation = embed(case,q)
            upstream, status = actual(state,allocation)
            if tentative["feasible"]:
                expected = min(Fraction(v,n) for v,n in zip(q,case["need"]) if n>0)
                require(status=="feasible" and abs(upstream-float(expected))<1e-12
                        and abs(tentative["primary"]-float(expected))<1e-12, (scenario,q,tentative,upstream,status))
                counters["feasible"] += 1
                counters["zero_primary_feasible"] += expected==0
            else:
                require(status=="infeasible(assertion)" and tentative["primary"]==0,
                        (scenario,q,tentative,status))
                counters[tentative["failure"]] += 1
        counts[scenario] = counters
    require(counts["hard_closure"]["feasible"] == counts["hard_closure"]["zero_primary_feasible"],
            "Hard closure should force zero for every feasible candidate")
    require(counts["inactive_zero_demand"]["feasible"] > counts["inactive_zero_demand"]["zero_primary_feasible"],
            "A zero-demand zone should not force zero")

    def compare(case,q,**kwargs):
        t = toy(case,{"units":list(q)})
        state, plan = embed(case,q,**kwargs)
        s,status = actual(state,plan)
        return {"released_toy":t,"pinned_transport":{"status":status, "least_served":s}}

    base = dict(need=[3,2],stock=7,capacity=[6,4])
    examples = {
        "fractional":compare(base,[1.5,1.]),
        "in_horizon_arrival_loss":compare(base,[2,2],fraction=.5),
        "handling_limit":compare(base,[2,2],handling=3),
        "cargo_weighted_route":compare(dict(need=[3,2],stock=7,capacity=[2,2]),[2,2],service=1),
        "over_demand":compare(base,[4,2]),
        "negative_tolerance":compare(base,[-5e-7,1.]),
    }
    require(examples["fractional"]["pinned_transport"]["status"]=="feasible" and
            examples["fractional"]["released_toy"]["failure"]=="invalid_quantity", "Fractional distinction lost")
    require(examples["in_horizon_arrival_loss"]["released_toy"]["primary"] ==
            2*examples["in_horizon_arrival_loss"]["pinned_transport"]["least_served"], "Timing distinction lost")
    for key in ("handling_limit","cargo_weighted_route","over_demand"):
        require(examples[key]["released_toy"]["feasible"] and
                examples[key]["pinned_transport"]["status"]=="infeasible(assertion)", key)
    require(examples["negative_tolerance"]["pinned_transport"]["least_served"]<0, "Raw tolerance distinction lost")

    empty = dict(need=[0,0],stock=3,capacity=[2,2])
    state, plan=embed(empty,[0,0])
    _,empty_status=actual(state,plan)
    require(empty_status=="undefined(no positive demand)", "Frozen all-zero minimum unexpectedly defined")
    try:
        toy(empty,{"units":[0,0]})
    except ValueError:
        toy_empty="undefined(no positive demand)"
    else:
        raise ValueError("Released toy all-zero minimum unexpectedly defined")
    malformed = {
        "vector_size":toy(base,{"units":[1]}),
        "boolean":toy(base,{"units":[True,1]}),
        "negative":toy(base,{"units":[-1,1]}),
        "typed_string":toy(base,{"units":["1",1]}),
    }
    require([m["failure"] for m in malformed.values()] == ["invalid_shape"]+["invalid_quantity"]*3,
            "Toy parser behavior changed")
    try:
        toy(base,None)
    except AttributeError:
        none_behavior="not implemented in released toy (no record-level wrapper)"
    else:
        raise ValueError("Missing plan handling unexpectedly implemented")
    total=sum(v["feasible"]+v["stock"]+v["route"] for v in counts.values())
    result = dict(scope="narrow synthetic score/acceptance parity only; full protocol feasibility gate remains open",
                  sources=inputs, participants=0, total_common_enumerated_plans=total,
                  common_fixtures=counts, distinct_feasibility_or_scoring_examples=examples,
                  all_zero_demand={"toy":toy_empty,"transport":empty_status},
                  invalid_toy_envelopes=malformed,
                  missing_or_timeout={"observed_pinned_behavior":none_behavior,"required_protocol":"unscored, not a submitted zero"},
                  runtime={"python":sys.version.split()[0],"numpy":np.__version__})
    print(json.dumps(result,sort_keys=True,indent=2,allow_nan=False))


if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError) as e:
        print(f"PARITY CHECK FAILED: {e}", file=sys.stderr)
        sys.exit(1)
