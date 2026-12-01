#!/usr/bin/env python3
"""Certify a narrow Batch 14 solver domain without any research datasets."""
import ast
from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha1
from itertools import product
import json
from pathlib import Path
import platform
import sys

import numpy as np
import scipy
from scipy.optimize import linprog

FROZEN_BLOB = "6775505be32542eaee0c4fa2c8f4865b39efb0c8"
CASES = {
    "odd_stock": ((2, 2), (3, 3), (F(1), F(1)), 3, 7),
    "half_arrival": ((2, 2), (3, 3), (F(1, 2), F(1)), 3, 7),
    "handling_binding": ((2, 2), (3, 3), (F(1), F(1)), 7, 2),
    "hard_closure": ((2, 2), (0, 2), (F(1), F(1)), 3, 7),
}


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def pinned_solver(path):
    raw = path.read_bytes()
    check(sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == FROZEN_BLOB,
          "frozen transport solver blob mismatch")
    module = ast.parse(raw, filename=str(path))
    want = {"CARGO", "VOLUME", "SERVICES", "SIZE", "STOCK_MATRIX", "ROUTE_MATRIX",
            "VOLUME_ROW", "VULNERABILITY_WEIGHT", "Stage", "proportional", "limits",
            "constraints", "bounds", "solve", "dispatch", "verify"}
    selected = {}
    for node in module.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            name = target.id if isinstance(target, ast.Name) else "SERVICES" if (
                isinstance(target, ast.Tuple)
                and all(isinstance(t, ast.Name) for t in target.elts)
                and [t.id for t in target.elts] == ["SERVICES", "ZONES"]) else None
        else:
            name = None
        if name in want:
            check(name not in selected, f"duplicate definition: {name}")
            selected[name] = node
    check(set(selected) == want, "pinned solver definitions missing")
    # Two artificial zones; numerical vulnerability unused by maxmin.
    ns = dict(np=np, dataclass=dataclass, linprog=linprog, VULNERABILITY=np.array([.2, .8]),
              __name__="__main__")
    exec(compile(ast.Module(body=list(selected.values()), type_ignores=[]),
                 str(path), "exec", optimize=0), ns)
    check(ns["VOLUME"][0] == ns["CARGO"][0] == 1, "fixture cargo/volume must be one")
    return ns


def oracle(need, route, rate, stock, handling):
    usable = [i for i, r in enumerate(route) if r > 0]
    available = min(stock, handling)
    caps = [min(F(r), F(n) / a) for r, n, a in zip(route, need, rate, strict=True)]
    load = [F(n) / a for n, a in zip(need, rate, strict=True)]
    # The solver's objective omits a closed zone. Reporting must retain its need.
    upper = min([F(1), F(available) / sum(load[i] for i in usable)]
                + [caps[i] / load[i] for i in usable])
    attaining = [upper * load[i] if i in usable else F(0) for i in range(2)]
    check(sum(attaining) <= available and all(a <= c for a, c in zip(attaining, caps)),
          "analytic certificate infeasible")
    integer = []
    for x in product(*(range(c.numerator // c.denominator + 1) for c in caps)):
        if sum(x) <= available:
            y = tuple(a * q for a, q in zip(rate, x))
            integer.append((min(v / n for v, n in zip(y, need)), sum(y), x))
    best = max(row[:2] for row in integer)
    ties = [list(row[2]) for row in integer if row[:2] == best]
    return usable, upper, len(integer), best, ties


def main():
    ns = pinned_solver(Path(sys.argv[1]))
    records = {}
    for name, case in CASES.items():
        need, route, rate, stock, handling = case
        active, maxmin, count, best, ties = oracle(*case)
        demand = np.zeros((ns["SERVICES"], 2))
        demand[0] = need
        arrivals = np.ones_like(demand)
        arrivals[0] = [float(a) for a in rate]
        initial = ns["Stage"](demand, np.r_[stock, np.zeros(ns["SERVICES"] - 1)],
                              np.array(route), arrivals, handling)
        sent = ns["dispatch"](initial, "maxmin", 0.)
        served = ns["verify"](initial, sent, 0.).sum(axis=0)
        frac = served / np.array(need)
        check(abs(min(frac[active]) - float(maxmin)) <= 1.1e-8, name)
        audited_min = maxmin if len(active) == len(need) else F(0)
        check(abs(min(frac) - float(audited_min)) <= 1.1e-8, name)
        check(audited_min >= best[0], name)
        if name == "odd_stock":
            check(np.allclose(sent[0], [1.5, 1.5], atol=3e-8, rtol=0), name)
            check(np.rint(np.array([1.5, 1.5])).sum() > stock, "round-up violates stock")
            check(all(v < 2 for v in np.floor(sent[0])), "floor example")
        records[name] = {
            "certified_continuous_optimizer_min": str(maxmin),
            "certified_continuous_all_need_min": str(audited_min),
            "integer_all_need_min": str(best[0]),
            "integer_total_delivered_at_best_min": str(best[1]),
            "integer_lexopt_allocation": min(ties),
            "integer_optimal_tie_count": len(ties),
            "integer_feasible_plan_count": count,
            "continuous_integer_all_need_gap": str(audited_min - best[0]),
        }
    print(json.dumps({"fixtures": records, "python": platform.python_version(),
                      "numpy": np.__version__, "scipy": scipy.__version__,
                      "frozen_solver_git_blob": FROZEN_BLOB}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
