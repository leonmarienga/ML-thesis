"""Historical denominator sensitivity only: no fits or predictions."""
import csv, hashlib, pathlib, sys
from datetime import date
from collections import Counter

p=pathlib.Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest() == '319a45fc486dbf1dc07e3b7190256575cca9031144ecdac294d86b008f8b0e92'
with p.open(newline='') as f:
    raw=list(csv.DictReader(f))
def parse(row,name):
    return date.fromisoformat(row[name][:10]) if row[name] else None
def band(rows): # Archived zero-based labels: 4 is displayed Band 5
    return [r for r in rows if int(r['actual_band'])==4]
def groups(rows):
    return len({r['event_group'] for r in rows})
assert len(raw)==971 and all(2010<=int(r['fyDeclared'])<=2024 for r in raw)
non=[r for r in raw if r['incidentType']!='Biological']
assert len(non)==912 and len({r['disasterNumber'] for r in non})==912
d=[r for r in non if parse(r,'declaration')>=date(2012,10,1)]
assert len(d)==689
all_b=band(d)
assert len(all_b)==5 and groups(all_b)==5
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['first_held_fy','held_declarations','held_band5_declarations','held_band5_archived_group_ids',
            'first_fold_train_declarations','first_fold_train_band5_declarations','first_fold_train_band5_archived_group_ids',
            'held_band5_declaration_ids'])
for yr in range(2013,2025):
    held=[r for r in d if int(r['fyDeclared'])>=yr]
    fold=[r for r in held if int(r['fyDeclared'])==yr]
    cutoff=min(parse(r,k) for r in fold for k in ['start','declaration'] if parse(r,k))
    ban={r['event_group'] for r in fold}
    train=[r for r in d if int(r['fyDeclared'])<yr and (parse(r,'end') or parse(r,'start'))<cutoff and r['event_group'] not in ban]
    hb,tb=band(held),band(train)
    w.writerow([yr,len(held),len(hb),groups(hb),len(train),len(tb),groups(tb),
                '|'.join(sorted(r['disasterNumber'] for r in hb))])
