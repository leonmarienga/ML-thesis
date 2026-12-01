"""Outcome-blind Henri station metadata probe; no observations or model data."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import argparse
import hashlib
import json
import math
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
BASE = 'https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations'
SITES = {'8461490': (41.35500, -72.08670), '8510560': (41.04830, -71.96000)}
KEEP = ('id', 'name', 'lat', 'lng', 'shefcode', 'affiliations', 'timezone')
PAIRS = [(s, p) for s in SITES for p in ('station', 'datums')]
CAP = 8 * 1024

def fetch(pair):
    station, product = pair
    path = '' if product == 'station' else '/datums'
    url = f'{BASE}/{station}{path}.json?units=metric'
    with urlopen(url, timeout=10) as r:
        if r.status != 200 or r.geturl() != url:
            raise ValueError('unexpected redirect or response')
        body = r.read(CAP + 1)
    if len(body) > CAP:
        raise ValueError('per-request metadata ceiling')
    data = json.loads(body)
    if product == 'station':
        obj, = data['stations']
        if obj['id'] != station:
            raise ValueError('wrong station identity')
        extract = {k: obj[k] for k in KEEP}
    else:
        if data['units'] != 'meters' or data['self'] != f'{BASE}/{station}/datums.json':
            raise ValueError('wrong datum identity or units')
        extract = {k: data[k] for k in ('units','epoch','accepted','ctrlStation')}
        extract['reference_elevations_metres'] = {
            e['name']: e['value'] for e in data['datums']
            if e['name'] in ('STND','MSL','NAVD88','MLLW')
        }
        if set(extract['reference_elevations_metres']) != {'STND','MSL','NAVD88','MLLW'}:
            raise ValueError('missing datum')
    return {'station':station, 'metadata_type':product, 'url':url, 'http':200,
            'bytes':len(body), 'payload_sha256':hashlib.sha256(body).hexdigest(),
            'extract':extract}

def audit(rows):
    by_pair = {(r['station'],r['metadata_type']):r['extract'] for r in rows}
    if len(rows) != 4 or set(by_pair) != set(PAIRS):
        raise ValueError('missing or duplicate station evidence')
    result = {}
    for sid,(old_lat,old_lon) in SITES.items():
        s = by_pair[sid,'station']
        d = by_pair[sid,'datums']
        lat,lon=s['lat'],s['lng']
        a=math.sin(math.radians(lat-old_lat)/2)**2 + (math.cos(math.radians(lat))*math.cos(math.radians(old_lat))*math.sin(math.radians(lon-old_lon)/2)**2)
        distance = 2*6371008.8*math.asin(math.sqrt(a))
        z=d['reference_elevations_metres']
        accepted=datetime.strptime(d['accepted'], '%b %d %Y').date()
        result[sid]={'current_vs_historical_document_coordinate_separation_m': round(distance, 1),
                     'current_local_MSL_minus_NAVD88_m':round(z['MSL']-z['NAVD88'],3),
                     'current_datum_acceptance_predates_Henri':accepted.isoformat() < '2021-08-22'}
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--fetch',action='store_true')
    args=p.parse_args()
    fixture=HERE/'receipts.json'
    if args.fetch:
        fixture=HERE/"fresh-receipts.json"
        if (HERE/"fresh-receipts.json").exists():
            raise ValueError('retained receipt may not be overwritten; replay offline')
        with ThreadPoolExecutor(max_workers=4) as ex:
            rows=list(ex.map(fetch,PAIRS))
        obj={'retrieved_utc':datetime.now(timezone.utc).isoformat(), 'rows':rows,
             'offline_summary':audit(rows)}
        fixture.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
    obj=json.loads(fixture.read_text())
    summary=audit(obj['rows'])
    if summary != obj['offline_summary']:
        raise ValueError('stored audit mismatch')
    print(json.dumps(summary,indent=2))
if __name__ == '__main__':
    main()
