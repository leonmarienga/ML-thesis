"""Rebuild bounded, label-free frame from capture bytes. Python standard library."""
from base64 import b64decode
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import csv
import gzip
import json

ROOT = Path(__file__).resolve().parent
KEYS = ('disasterNumber', 'femaDeclarationString', 'state', 'fyDeclared',
        'declarationType', 'declarationDate', 'incidentType', 'declarationTitle',
        'incidentBeginDate')
START, END = date(2026, 1, 1), date(2026, 4, 1)


def utc(value):
    if type(value) is int:
        # ArcGIS represents source UTC timestamps in epoch milliseconds.
        moment = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=value)
    else:
        moment = datetime.fromisoformat(value)
    if moment.utcoffset() != timedelta(0):
        raise ValueError("non-UTC timestamp")
    return moment


def normalize(row):
    if set(row) != set(KEYS):
        raise ValueError("Unexpected schema; refuse additional fields")
    n, identity, state, fy, kind, stamp, hazard, title, begin = (row[k] for k in KEYS)
    if (type(n) is not int or identity != f'DR-{n}-{state}' or fy != 2026 or kind != 'DR'
            or not START <= utc(stamp).date() < END or utc(begin) > utc(stamp)):
        raise ValueError("Frame or key violation")
    return n, identity, state, utc(stamp), hazard, title, utc(begin)


def read_frame(primary, gis):
    meta = primary['metadata']
    records = primary['DisasterDeclarationsSummaries']
    if meta['skip'] != 0 or not 0 < len(records) == meta['count'] < meta['top']:
        raise ValueError("Primary capture incomplete")
    if gis.get('exceededTransferLimit') or gis.get('error'):
        raise ValueError("Corroboration incomplete")
    counts = Counter(map(normalize, records))
    if len({x[0] for x in counts}) != len(counts):
        raise ValueError("Conflicting declaration rows")
    other = [normalize(f['attributes']) for f in gis['features']]
    if len(other) != len(counts) or set(other) != set(counts):
        raise ValueError("Projection disagreement")
    return counts


def capture(name):
    data = gzip.decompress(b64decode((ROOT / f'{name}.json.gz.b64').read_bytes()))
    expected = dict(reversed(line.split()) for line in (ROOT / 'CAPTURE_SHA256.txt').read_text().splitlines())
    if sha256(data).hexdigest() != expected[f'{name}.json']:
        raise ValueError("Capture digest mismatch")
    return json.loads(data)


def main():
    episodes = {}
    with (ROOT / 'EPISODE_EVIDENCE.tsv').open() as handle:
        for row in csv.DictReader(handle, delimiter='\t'):
            if row['membership'] == 'in-frame':
                episodes[row['id']] = row['episode']
    counts = read_frame(capture('openfema_full'), capture('gis'))
    if set(episodes) != {x[1] for x in counts}:
        raise ValueError("Missing episode adjudication")
    with (ROOT / 'FRAME.tsv').open('w', newline='') as handle:
        out = csv.writer(handle, delimiter='\t', lineterminator='\n')
        out.writerow(('declaration', 'jurisdiction', 'declared_utc_date', 'incident_begin_utc_date',
                      'incident_type', 'title', 'source_area_rows', 'episode',
                      'earliest_day_after_maturity_floor', 'outcome_access', 'review_clock'))
        for row in sorted(counts):
            _, identity, state, stamp, hazard, title, origin = row
            when, begin = stamp.date(), origin.date()
            # The frame months exclude Feb 29 in 2026; no leap-day clamp needed here.
            floor = when.replace(year=when.year+3) + timedelta(days=91)
            out.writerow((identity, state, when, begin, hazard, title, counts[row], episodes[identity],
                          floor, 'UNOPENED', 'UNVERIFIED'))


if __name__ == '__main__':
    main()
