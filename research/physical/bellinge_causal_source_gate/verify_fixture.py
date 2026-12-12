"""Reproduce two counterexamples prompted by the released cleaning code."""
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd

t=pd.to_datetime(['2010-08-01 21:29:08','2010-08-01 21:31:10'])
raw=pd.Series([0.230,0.229],index=t)
res=raw.resample('min').mean()
filled=res.interpolate(method='linear',limit=5)
assert res.index[1]==pd.Timestamp('2010-08-01 21:30:00')
assert filled.iloc[1]==0.2295
assert len(raw.loc[:'2010-08-01 21:30:00'])==1

long_gap=pd.Series([0.0]+[float('nan')]*11+[12.0])
v=long_gap.interpolate(method='linear',limit=5)
assert v[1:6].tolist()==[1.0,2.0,3.0,4.0,5.0]
assert v[6:12].isna().all()

t=datetime(2019,10,27,2,30,tzinfo=ZoneInfo('Europe/Copenhagen'))
assert t.replace(fold=1).timestamp()-t.replace(fold=0).timestamp()==3600
assert (4096 or 6144)==4096 and 6144!=(4096 or 6144)
print('Three fixtures passed: future-neighbor fill, five filled slots inside a long gap, and ambiguous DST/base-code distinction.')
