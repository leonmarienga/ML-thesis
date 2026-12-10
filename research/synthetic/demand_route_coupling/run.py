"""Emit the exact prespecified RQ4 ledgers, with no external inputs."""
import csv
from itertools import product
from pathlib import Path

PLANS = [(w, e, 8-w-e) for w in range(9) for e in range(9-w)]
STATES = [(8, 2, 0), (8, 2, 1), (2, 8, 0), (2, 8, 1)]


def state_score(plan, state):
    w, e, h = plan
    dw, de, open_w = state
    local_w, local_e = min(w, dw), min(e, de)
    pairs = product(range(1+(dw-local_w)*open_w), range(1+de-local_e))
    return max((min((local_w+x)*8//dw, (local_e+y)*8//de), local_w+local_e+x+y)
               for x, y in pairs if x+y <= h)


def write_csv(path, header, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def run(output):
    output.mkdir(parents=True, exist_ok=True)
    world = {p: [state_score(p, s) for s in STATES] for p in PLANS}
    laws = {}
    for k in range(21):
        weights = (k, 20-k, 20-k, k)
        laws[k] = {p: tuple(sum(weight*s[i] for weight, s in zip(weights, world[p]))
                            for i in (0, 1)) for p in PLANS}
    def best(scores):
        rank = max(scores.values())
        tied = sorted(p for p in scores if scores[p] == rank)
        return tied[0], len(tied)
    robust_scores = {p: tuple(min(laws[k][p][i] for k in laws) for i in (0, 1))
                     for p in PLANS}
    robust, robust_ties = best(robust_scores)
    independent, independent_ties = best(laws[10])
    write_csv(output/'WORLD.csv', ['w','e','h','state','min_fill_times_8','total'],
              [(*p, i, *s) for p in PLANS for i,s in enumerate(world[p])])
    write_csv(output/'LAWS.csv', ['k','w','e','h','expected_min_fill_times_320','expected_total_times_40'],
              [(k,*p,*scores[p]) for k,scores in laws.items() for p in PLANS])
    rows = []
    for k,scores in laws.items():
        optimum, ties = best(scores)
        for role,p,n in [('best',optimum,ties),('independent',independent,independent_ties),
                         ('robust',robust,robust_ties),('equal_local',(4,4,0),0)]:
            rows.append((k,role,*p,*scores[p],scores[optimum][0]-scores[p][0],n))
    write_csv(output/'SUMMARY.csv', ['k','role','w','e','h','expected_min_fill_times_320',
              'expected_total_times_40','gap_times_320','selection_ties_or_0'], rows)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
