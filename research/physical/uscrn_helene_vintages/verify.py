from pathlib import Path
from datetime import datetime,timedelta
from decimal import Decimal
import csv,json
root=Path(__file__).resolve().parent
def load(name):
    with (root/name).open() as f:
        return list(csv.DictReader(f))
def parse(t):
    return datetime.strptime(t,'%Y%m%d%H%M')
year=load('yearly_extract.csv')
bulletins=load('bulletin_extract.csv')
assert {r['station_id'] for r in year+bulletins}=={'53878'}
start=parse('202409270000')
assert [parse(r['ending_utc']) for r in year]==[start+timedelta(hours=k) for k in range(1,25)]
lookup={r['ending_utc']:Decimal(r['yearly_mm']) for r in year}
assert all(x>=0 for x in lookup.values())
assert len(bulletins)==4
assert [parse(r['ending_utc']) for r in bulletins]==[start+timedelta(hours=k) for k in range(12,16)]
changes=[]
for b in bulletins:
    end=parse(b['ending_utc'])
    filename=parse(b['filename_clock_utc'])
    assert filename-end==timedelta(hours=1)
    header=b['header_ddhhmm']
    header_agrees_with_day=header[:2]==filename.strftime('%d')
    delta=lookup[b['ending_utc']]-Decimal(b['bulletin_mm'])
    changes.append({'ending_utc':b['ending_utc'],'yearly_minus_bulletin_mm':str(delta),
                    'header_day_matches_filename':header_agrees_with_day})
assert [Decimal(c['yearly_minus_bulletin_mm']) for c in changes]==[0,Decimal('-0.2'),Decimal('0.2'),0]
assert sum(Decimal(c['yearly_minus_bulletin_mm']) for c in changes)==0
assert sum(c['header_day_matches_filename'] for c in changes)==1
print(json.dumps({'yearly_utc_day_mm':str(sum(lookup.values())),
                  'yearly_peak_mm':str(max(lookup.values())),'hourly_changes':changes},indent=2))
