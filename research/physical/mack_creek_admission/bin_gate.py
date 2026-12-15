"""Fixture-only interval-end reducer; source flags/receipt rules still require admission."""
from datetime import datetime, timedelta, timezone
from decimal import Decimal

PST = timezone(timedelta(hours=-8))

def label_to_utc(text):
    value = datetime.fromisoformat(text)
    if value.tzinfo is not None:
        raise ValueError("expected provider's naive fixed-PST field")
    return value.replace(tzinfo=PST).astimezone(timezone.utc)

def bin_total(end, minutes, rows):
    """Return None unless complete accepted 5-minute interval-end inputs exist."""
    if minutes not in (15,60) or end.tzinfo != timezone.utc or end.minute % minutes or end.second or end.microsecond:
        raise ValueError("off-grid bin")
    index={}
    for label, depth, accepted in rows:
        t=label_to_utc(label)
        if end-timedelta(minutes=minutes) < t <= end:
            if t in index:
                raise ValueError("duplicate source key")
            index[t]=(depth,accepted)
    expected={end-timedelta(minutes=k) for k in range(0,minutes,5)}
    if set(index)!=expected:
        return None
    if any(d is None or not ok or not d.is_finite() or d < 0 for d,ok in index.values()):
        return None
    return sum((d for d,_ in index.values()),Decimal(0))

def check():
    from itertools import permutations
    q=Decimal
    z=label_to_utc('2021-07-01 00:00:00')
    assert z.isoformat()=='2021-07-01T08:00:00+00:00'
    a=[(f'2021-06-30 23:{m:02}:00',q(1),True) for m in range(5,60,5)]+[('2021-07-01 00:00:00',q(1),True)]
    left=('2021-06-30 23:00:00',q(99),True)
    right=('2021-07-01 00:05:00',q(99),True)
    assert bin_total(z,60,[right,*a,left])==12
    assert sum(bin_total(z-timedelta(minutes=k),15,a) for k in range(0,60,15))==12
    for order in permutations(a[-3:]):
        assert bin_total(z,15,order)==3
    for replacement in [(None,True),(q(1),False),(q('NaN'),True),(q(-1),True)]:
        assert bin_total(z,15,a[-3:-1]+[(a[-1][0],*replacement)]) is None
    assert bin_total(z,15,a[-2:]) is None
    assert bin_total(z,15,[*a[:-1],('2021-07-01 00:01:00',q(1),True)]) is None
    assert bin_total(z,15,[(k,q(0),True) for k,_,_ in a[-3:]])==0
    try:
        bin_total(z,15,[*a,a[-1]])
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate accepted')
    for minutes in (0,7):
        try:
            bin_total(z,minutes,a)
        except ValueError:
            pass
        else:
            raise AssertionError('bad interval accepted')
    print('PASS fictional fixed-PST, midnight, same-window aggregation, 6 row orders, missing/rejected/nonfinite/negative/off-grid/duplicate/zero cases')

if __name__=='__main__':
    check()
