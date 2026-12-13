"""Reconcile only the transcribed public accounting aggregates."""
import csv
from datetime import date
from decimal import Decimal
from pathlib import Path

def read(path):
    with Path(path).open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))

rows = read('SOURCES.tsv')
assert len(rows) == len({r['id'] for r in rows}) == 16
assert all(r['fields_absent'] for r in rows)
def amount(k, unit='USD_millions'):
    row, = [r for r in rows if r['id'] == k]
    assert row['unit'] == unit
    return Decimal(row['amount'])

for v in ('s','d'):
    assert amount(v+'_tx') + amount(v+'_la') == amount(v+'_all')
assert amount('s_tx') == 2758 + 3126 and amount('s_la') == 11
delta = tuple(int(amount('d_'+k) - amount('s_'+k)) for k in ('tx','la','all','ops'))
assert delta == (-41,-1,-42,-5)
assert amount('s_ops_q4') == -7
epa = sum(amount('epa_'+k, 'USD') for k in ('personnel','travel','site_travel','expenses','contracts'))
assert epa == amount('epa_total','USD') == Decimal('11034577.96')
assert amount('gao_ma') == 264
decl = read('DECLARATIONS.tsv')
assert {r['id'] for r in decl} == {'4332','3382','4345'} and len(decl) == 3
assert {r['episode'] for r in decl} == {'AL092017'}
cutoff = date(2018,9,30)
ages = {r['id']:(cutoff-date.fromisoformat(r['declaration_date'])).days for r in decl}
assert ages == {'4332':401,'3382':398,'4345':349}
print('16 audit entries; two rounded DRF totals reconcile; the later-minus-earlier changes are -41/-1/-42/-5 USD million (TX/LA/total/Operations).')
print('Five EPA expenditure lines sum to USD 11,034,577.96.')
print('Three sourced declaration dates map to one storm; Sep cutoff is 401/398/349 calendar days later.')
print('Transcript and arithmetic verification only. No record admits a comparable Mission Assignment target.')
