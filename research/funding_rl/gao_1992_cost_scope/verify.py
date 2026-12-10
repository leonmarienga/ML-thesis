"""Reconcile printed totals, retaining Guam unallocated detail as unknown."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCATIONS = ('FL', 'LA', 'HI', 'GU')


def read(name):
    with (HERE / name).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def band(kusd):
    return 1+sum(kusd >= threshold for threshold in (100,1000,50000,200000,500000))


def run():
    rows, totals = read('COMPONENTS.csv'), read('TOTALS.csv')
    assert len(rows) == 39 and len(totals) == 2
    for t in totals:
        a = [r for r in rows if r['agency']==t['agency']]
        assert len(a) == (18 if t['agency']=='DOD' else 21)
        assert len({r['cost_category'] for r in a}) == len(a)
        complete = [k for k in LOCATIONS if all(r[k] != '' for r in a)]
        missing = set(LOCATIONS)-set(complete)
        assert missing == (set() if t['agency']=='DOD' else {'GU'})
        assert all(not r[k] for r in a for k in missing)
        assert all(sum(int(r[k]) for k in complete)==int(r['printed_total']) for r in a)
        for k in complete:
            assert sum(int(r[k]) for r in a)==int(t[k])
        assert (sum(int(r['printed_total']) for r in a)+sum(int(t[k]) for k in missing)
                == sum(int(t[k]) for k in LOCATIONS) == int(t['printed_total']))
    out = csv.writer(__import__('sys').stdout,lineterminator='\n')
    out.writerow(('location','dod_kusd','usace_kusd','mixed_scope_sum_kusd',
                  'dod_band_if_mistyped','usace_band_if_mistyped','mixed_band_if_mistyped'))
    for location in LOCATIONS+('printed_total',):
        d,u = [int(r[location]) for r in totals]
        out.writerow((location,d,u,d+u,band(d),band(u),band(d+u)))


if __name__ == '__main__':
    run()
