import json
from datetime import date
from pathlib import Path
p=Path(__file__).parent
j=json.loads((p/'ledger.json').read_text())
g=json.loads((p/'gate.json').read_text())
n=0
for r in j['rows']:
    for fence in j['day_fences']:
        end=date.fromisoformat(fence)
        late=lambda raw: (date.fromisoformat(raw)-end).days>=0
        assert late(r['edition']) and r['unit_rate'] is None
        assert g[n]==dict(id=r['id'],fence=fence,edition_late=True,
            action_late=None if r['action'] is None else late(r['action']),rate_admitted=False)
        n+=1
assert n==len(g)==12
print('Twelve date-gate cells agree; zero authenticated unit rates.')
