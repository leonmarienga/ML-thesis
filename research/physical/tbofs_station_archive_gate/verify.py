"""Cross-check downloaded forecast names, dates, geometry and scoped release gates."""
import json,re
from datetime import datetime
from hashlib import sha256
from math import cos, hypot, radians
from pathlib import Path

obj=json.loads(Path('OBJECTS.json').read_text())
headers=json.loads(Path('HEADERS.json').read_text())
gauge=json.loads(Path('STATION.json').read_text())
assert len(headers)==len(obj['downloads'])==4
assert gauge['id']=='8726520' and gauge['name']=='St. Petersburg'
assert obj['catalogs']['20240926']['selected']==[]
assert obj['catalogs']['20240926']['day_exact_objects']==0
assert obj['catalogs']['20240926']['most_recent_listed_day']>'20240926'
assert headers[0]["station_coordinates_pairs_sha256"] == headers[1]["station_coordinates_pairs_sha256"]
assert headers[2]["station_coordinates_pairs_sha256"] == headers[3]["station_coordinates_pairs_sha256"]
assert headers[0]["station_coordinates_pairs_sha256"] != headers[2]["station_coordinates_pairs_sha256"]
x0,x1=[h["station_coordinates_lon_lat"] for h in (headers[0],headers[2])]
assert len(x0) == len(x1) == 71 and x0[0]!=x1[0] and x0[1:]==x1[1:]
a,b=x0[0]; c,d=x1[0]
assert 1687 < 6371008.8*hypot(radians(d-b),radians(c-a)*cos(radians((d+b)/2))) < 1689
for m,h in zip(obj['downloads'],headers):
    name=m['name']
    assert name==h['name']==h['global']['file']==h['global']['sta_file']
    day,cycle=re.fullmatch(r'nos\.tbofs\.stations\.forecast\.(\d{8})\.t(00|12)z\.nc',name).groups()
    assert m['modified'][:10]=='2024-02-08' and m['http_last_modified'].startswith('Thu, 08 Feb 2024 ')
    assert h['global']['history'].startswith('ROMS/TOMS, Version '+('3.7' if day=='20201111' else '4.1'))
    origin=datetime.strptime(day+cycle,'%Y%m%d%H')
    assert h['first_time']==origin.isoformat()
    end=datetime.fromisoformat(h['last_time'])
    assert (end-origin).total_seconds()==(h['ocean_time_n']-1)*h['spacing_seconds'][0]==48*3600
    assert h['zeta_dimensions']==[['ocean_time',481],['station',71]]
    assert h['zeta_attributes']['units']=='meter' and all('datum' not in k.lower() for k in h['zeta_attributes'])
    n=h['nearest_grid_point_to_8726520']; x,y=n['lon_lat']
    chord=6371008.8*hypot(radians(y-gauge['lat']),radians(x-gauge['lng'])*cos(radians((y+gauge['lat'])/2)))
    assert abs(chord-n['separation_m'])<.01 and n['zero_based_index']==11
print('Four forecast headers verified: two storm dates, 48-hour spans, 71 coordinate entries with one changed index, two ROMS versions, 396 m approximate nearest-node offset.')
print('September 26, 2024 absent in the consulted NCEI catalog; first publication and historical vertical-datum/station mapping not established.')
