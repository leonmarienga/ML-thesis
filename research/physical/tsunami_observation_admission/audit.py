"""Verify two archived Honolulu observation editions; no forecasting or fitting."""
import gzip
import hashlib
import json
from collections import Counter
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = {
    '20100227': ('1e38acc6d0192802fd763e20a33b431f7b949b1f76b92b5ac540cefec6d922a1', 'c88d1a5280542b83bf267e1fed5bb4a9b97b8050b8ae2d7d7cf4e3f0c6ac86cd'),
    '20110311': ('f70cde6e09afd39b751f828239b8215b4654135716c3d64b12448a71941d559e', 'e1f25b3d005ec85952bcdc0db9f453e8dfd366ffb8d8890d3cbf08df77c5084f'),
}

def data(day, interval):
    digest = MANIFEST[day][interval == 6]
    b = gzip.decompress((ROOT / (day + ('-6' if interval == 6 else '') + '.json.gz')).read_bytes())
    assert hashlib.sha256(b).hexdigest() == digest
    document = json.loads(b)
    assert document['metadata'] == {'id':'1612340','name':'Honolulu','lat':'21.3033','lon':'-157.8645'}
    rows = document['data']
    start = datetime.strptime(day, '%Y%m%d')
    keys = [(start + timedelta(minutes=m)).strftime('%Y-%m-%d %H:%M') for m in range(0,2880,interval)]
    assert [r['t'] for r in rows] == keys
    for row in rows:
        assert set(row) == ({'t','v','q','f','s'} if interval == 6 else {'t','v'})
        if interval == 6: assert row['q'] == 'v' and row['v']
    return rows

def millimetres(s):
    mm = Decimal(s) * 1000
    assert mm.is_finite() and mm == mm.to_integral_value()
    return int(mm)

def peak(rows):
    maximum = max(v for t,v in rows)
    return {'mm': maximum, 'first_utc': next(t for t,v in rows if v == maximum)}

def summarize(day):
    one, six = data(day,1), data(day,6)
    parsed = [(r['t'],millimetres(r['v'])) for r in one if r['v']]
    coarse = [(r['t'],millimetres(r['v'])) for r in six]
    diffs = [abs(a[1]-b[1]) for a,b in zip(
        [(r['t'],millimetres(r['v']) if r['v'] else None) for r in one[::6]], coarse
    ) if a[1] is not None]
    phase = [peak([(r['t'],millimetres(r['v'])) for r in one[i::6] if r['v']]) for i in range(6)]
    off = [i for i,r in enumerate(one) if not r['v']]
    missing_start = [i for i in off if i == 0 or one[i-1]['v']]
    missing_end = [i for i in off if i == len(one)-1 or one[i+1]['v']]
    return {'day':day, 'one_minute_available':len(parsed), 'verified_six_minute':len(six),
            'peak_one':peak(parsed), 'peak_six':peak(coarse), 'peak_by_one_minute_phase':phase,
            'matched':len(diffs), 'different':sum(x != 0 for x in diffs), 'max_abs_difference_mm':max(diffs),
            'quality_flags_six':dict(Counter(r['f'] for r in six)),
            'missing_one_inclusive':[[one[a]['t'],one[b]['t']] for a,b in zip(missing_start,missing_end,strict=True)]}
if __name__ == '__main__':
    print(json.dumps([summarize(day) for day in MANIFEST],indent=2,sort_keys=True))
