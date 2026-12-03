"""Independent manifest assertions, plus negative interface checks."""
from collections import Counter
from copy import deepcopy
import csv
from pathlib import Path

from replay import capture, read_frame

root = Path(__file__).resolve().parent
main, other = capture('openfema_full'), capture('gis')
records = main['DisasterDeclarationsSummaries']
counts = Counter((row['disasterNumber'], row['state'], row['declarationDate'][:10],
                  row['incidentBeginDate'][:10]) for row in records)
assert counts == {(4898,'TN','2026-02-06','2026-01-22'):95,
                  (4899,'MS','2026-02-06','2026-01-23'):83,
                  (4900,'LA','2026-02-18','2026-01-23'):18}
assert sum(counts.values()) == main['metadata']['count'] == 196
with (root / 'FRAME.tsv').open() as f:
    frame = list(csv.DictReader(f, delimiter='\t'))
assert {x['episode'] for x in frame} == {'E20260122-SOUTHERN-WINTER-STORM'}
assert [x['earliest_day_after_maturity_floor'] for x in frame] == [
    '2029-05-08', '2029-05-08', '2029-05-20']
assert [(x['outcome_access'], x['review_clock']) for x in frame] == [
    ('UNOPENED', 'UNVERIFIED')] * 3
with (root / 'EPISODE_EVIDENCE.tsv').open() as f:
    evidence = list(csv.DictReader(f, delimiter='\t'))
assert {x['id'] for x in evidence if x['membership']=='alias-candidate-only'} == {'DR-4908-SC'}

def reject(change):
    a, b = deepcopy(main), deepcopy(other)
    r = a['DisasterDeclarationsSummaries']
    change(a, b, r)
    try:
        read_frame(a, b)
    except ValueError:
        return
    raise AssertionError("Expected rejection")

reject(lambda a,b,r: r[0].update(fyDeclared=2025))
reject(lambda a,b,r: r[0].update(declarationType='EM'))
reject(lambda a,b,r: r[0].update(declarationDate='2026-04-01T00:00:00.000Z'))
reject(lambda a,b,r: r[0].update(declarationDate='2026-02-06T00:00:01.000Z'))
reject(lambda a,b,r: r[0].update(unexpectedField='fixture only'))
reject(lambda a,b,r: r.pop())
reject(lambda a,b,r: b.update(exceededTransferLimit=True))
reject(lambda a,b,r: b['features'].pop())
print("Verified 196 source rows, 3 declarations, 1 episode; 8 malformed-input rejections.")
