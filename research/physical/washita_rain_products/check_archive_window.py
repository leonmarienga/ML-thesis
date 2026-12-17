from datetime import date, datetime, time, timedelta, timezone

CST = timezone(timedelta(hours=-6))
UTC = timezone.utc
start = datetime.combine(date(2003, 5, 1), time(), CST)
stop = start + timedelta(days=7)
step = timedelta(minutes=5)
ends = [start+i*step for i in range(1, 2017)]
assert ends[-1] == stop and len(set(ends)) == 2016
assert all(start < end <= stop for end in ends)
assert ends[0].astimezone(UTC).isoformat() == '2003-05-01T06:05:00+00:00'
assert ends[-1].astimezone(UTC).isoformat() == '2003-05-08T06:00:00+00:00'
assert sum(end.astimezone(UTC).date() == date(2003,5,8) for end in ends) == 73
assert sum(end.date() == date(2003,5,8) for end in ends) == 1
request_start = datetime(2003,4,30,tzinfo=UTC)
request_stop = datetime(2003,5,9,23,59,59,tzinfo=UTC)
assert request_start <= start.astimezone(UTC) < stop.astimezone(UTC) <= request_stop
print('2016 expected slots; first end 2003-05-01 06:05 UTC; last end 2003-05-08 06:00 UTC')
print('May 8 contains 73 included UTC end stamps and one included CST end stamp')
print('bounded padded query encloses the target support; no archive behavior tested')
