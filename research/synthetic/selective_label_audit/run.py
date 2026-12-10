import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import comb

def counts(total=None, audit=None):
    a, b = audit if audit is not None else (0, 0)
    n = 2 if audit is not None else 4
    for u, v in product(range(n+1), repeat=2):
        x, y = a+u, b+v
        if total is None or x+y == total:
            yield F(5+x,12), F(5+x,6+x+y), F(11+y-x,48), comb(n,u)*comb(n,v)

def bounds(rows):
    rows = list(rows)
    metrics = list(zip(*rows))
    return [sum(metrics[3]), *(q for m in metrics[:3] for q in (min(m), max(m))), "established" if min(metrics[1]) >= F(4,5) else "ruled_out" if max(metrics[1]) < F(4,5) else "unresolved"]

def designs():
    yield ("unrestricted", "", ""), None, None
    for k in (0, 2, 4, 6, 8):
        yield ("fixed_unresolved_positives", k, ""), k, None
    for a,b in product(range(3), repeat=2):
        yield ("audit_two_per_stratum", a, b), None, (a,b)

if __name__ == "__main__":
    with Path(__file__).with_name("RESULTS.csv").open("w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(["design","condition_alert_or_total","condition_no_alert","completions","precision_lo","precision_hi","recall_lo","recall_hi","brier_lo","brier_hi","recall_80_percent"])
        for key,total,audit in designs():
            writer.writerow([*key,*bounds(counts(total,audit))])
