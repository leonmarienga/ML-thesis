from datetime import date, timedelta
lo = date(2021, 11, 11)
hi = date(2021, 11, 21)
print('archive\tentity\tstart_utc\tend_utc\tinterval')
for i in range((hi-lo).days):
    a, b = (f'{lo+timedelta(days=j)}T00:00:00Z' for j in (i,i+1))
    for source,entity,inc in [('IEM','FLWSEW/KSEW','[start,end)'),
                              ('IEM','FLSSEW/KSEW','[start,end)'),
                              ('USGS','USGS-12200500/00065/00011','[start,end]')]:
        print(source,entity,a,b,inc,sep='\t')
