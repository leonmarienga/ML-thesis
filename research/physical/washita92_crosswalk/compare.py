"""Compare source-specific, date-labeled discharge means, in cfs."""
from csv import DictReader
from datetime import date, timedelta
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import json
import sys

def read(path,key):
    rows = list(DictReader(path.open()))
    keys = [date.fromisoformat(r[key]) for r in rows]
    assert keys == [date(1992,5,16)+timedelta(days=i) for i in range(46)]
    return dict(zip(keys, rows, strict=True))

path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'washita92_daily'/'daily.csv'
assert sha256(path.read_bytes()).hexdigest()=='e9f9ca19596fc31378281afb76e4b107846f8d426b7361eca19cac7740ca97b0'
old=read(path,'date_as_printed')
current=read(Path(__file__).with_name('usgs_daily.csv'),'date')
out={}
for ac,uc in [('ars526_daily_cfs','USGS-07327447'),('ars521_daily_cfs','USGS-07327550')]:
    paired=[(d,D(old[d][ac]),D(current[d][uc])) for d in old if old[d][ac]]
    absdev=[abs(a-b) for _,a,b in paired]
    common=paired[1:] if len(paired)==46 else paired
    assert len(common)==45
    def persistence(i):
        return sum(abs(b[i]-a[i]) for a,b in zip(common[:-1],common[1:],strict=True))/44
    out[uc]={'paired':len(paired),'exact':absdev.count(D(0)),
      'mismatches':[(d.isoformat(),int(a),int(b)) for d,a,b in paired if a!=b],
      'api_only':[(d.isoformat(),int(D(current[d][uc]))) for d in old if not old[d][ac]],
      'maximum_abs_source_disagreement_cfs':int(max(absdev)),
      'common_pair_persistence_mae_cfs':{'USDA':float(persistence(1)),'USGS':float(persistence(2))}}
print(json.dumps(out,indent=2,sort_keys=True))
