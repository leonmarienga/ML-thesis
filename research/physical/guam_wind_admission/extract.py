"""Recreate compact, same-product native-field extracts from exact NOAA annual files."""
import csv
from hashlib import sha256
from pathlib import Path
import sys

YEARS={
 '2023':('661f1878fe5201fda1f30821a3e7d1c35960cfca7869f57d661b223a41841861','2023-05-24','2023-05-26'),
 '2026':('c7671c495d2944249b679a02bcaa0eb9cbc8f667c251ba7c4d6926754aa36b30','2026-04-13','2026-04-16'),
}
P=Path(__file__).resolve().parent
FIELDS='STATION Station_name DATE LATITUDE LONGITUDE ELEVATION'.split()+[
 'wind_gust'+tail for tail in ('','_Measurement_Code','_Quality_Code','_Report_Type','_Source_Code','_Source_Station_ID')]
for year,(digest,first,end) in YEARS.items():
    p=P/(year+'.psv')
    assert sha256(p.read_bytes()).hexdigest()==digest
    with p.open() as h, (Path(sys.argv[1])/(year+'_gust.psv')).open('w') as o:
        data=csv.DictReader(h,delimiter='|')
        assert set(FIELDS)<=set(data.fieldnames)
        writer=csv.DictWriter(o,delimiter='|',lineterminator='\n',fieldnames=FIELDS)
        writer.writeheader()
        for r in data:
            if first<=r['DATE'][:10]<end:
                writer.writerow({k:r[k] for k in FIELDS})
