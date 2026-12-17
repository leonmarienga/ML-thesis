"""Fictional minute-grid comparison, never an Idai shipment record."""
from collections import Counter
from datetime import datetime, timedelta
from itertools import product
c=Counter()
for day, sub, ready in product(range(3), range(0,1440,15), range(0,1440,15)):
    t=datetime(2000,1,1)+timedelta(minutes=sub)
    eta=datetime(2000,1,2)+timedelta(days=day,minutes=ready)
    # Only to expose the consequence of collapsing distinct endpoints:
    # invented readiness and requested service share eta in this fixture.
    hrs=(eta-t)/timedelta(hours=1)
    sop=hrs>=48
    bulletin=hrs>=24 and (day>0 or sub<=14*60)
    c[sop,bulletin]+=1
assert sum(c.values())==27648
print("passes_march22_sop,passes_march26_bulletin,fictional_slots")
for a in (False,True):
    for b in (False,True): print(int(a),int(b),c[a,b],sep=',')
