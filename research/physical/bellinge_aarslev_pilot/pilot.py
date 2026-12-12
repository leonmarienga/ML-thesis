"""Locked retrospective pilot. Inputs are the pinned parent raw and rain audits."""
import collections, contextlib, datetime as dt, hashlib, io, json, math, runpy, struct, sys, zlib
from pathlib import Path
import numpy as np

gate, weather, parent_mask = map(Path, sys.argv[1:4])
years = (2016, 2017, 2019)
def season(y):
    return dt.datetime(y,5,1), dt.datetime(y,9,1)
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

raw = gate/'range.raw'
assert digest(raw)=='e9289a24b6d13632938d0acadb8ad5622f99acf56edc2a67efba017ca9ae3923'
assert digest(weather/'audit.py')=='edfd5eba92f157f5783f3814c409c162e240f74f7a6d2928718a964b02348589'
argv=sys.argv
with contextlib.redirect_stdout(io.StringIO()):
    try:
        sys.argv=[str(weather/'audit.py'),str(weather),str(parent_mask)]
        rain_parent=runpy.run_path(str(weather/'audit.py'),run_name='__main__')
    finally:
        sys.argv=argv

def raw_lines():
    with raw.open('rb') as f:
        h=f.read(30)
        assert h[:4]==b'PK\x03\x04' and struct.unpack_from('<H',h,8)[0]==8
        n,x=struct.unpack_from('<HH',h,26)
        assert f.read(n+x)[:n]==b'2_raw_data/data-pG71F05R-D1-W1-BL2_M2-PV-SMO.txt'
        d=zlib.decompressobj(-15); crc=0; size=0; carry=b''
        for chunk in iter(lambda:f.read(128*1024),b''):
            p=d.decompress(chunk); crc=zlib.crc32(p,crc); size+=len(p)
            lines=(carry+p).split(b'\n'); carry=lines.pop(); yield from lines
        assert d.eof and not d.unused_data and not d.unconsumed_tail and not carry.strip()
        assert size==398213202 and crc==0x8ede91c2
lev={y:{} for y in years}; conflict={y:set() for y in years}; exact=collections.Counter()
rows=raw_lines()
assert [q.strip() for q in next(rows).split(b';')]==[b'PNT_NAME',b'TIME',b'VALUE',b'BASE',b'STATE']
for line in rows:
    if not line.strip():continue
    name,stamp,value,_,_=line.split(b';')
    assert name.strip()==b'G71F05R-D1-W1-BL2_M2-PV-SMO'
    s=stamp.strip(); y=int(s[:4])
    if y not in years or not b'.04.30'<=s[4:10]<=b'.09.01':continue
    time=dt.datetime.fromisoformat(s.decode().replace('.','-'))-dt.timedelta(hours=2)
    a,b=season(y)
    if not a<=time<b:continue
    k=(int((time-a).total_seconds())+59)//60
    if k>=(b-a).days*1440:continue
    v=float(value) if value.strip() else float('nan')
    if not math.isfinite(v) or not 0.1<=v<=150:continue
    item=(s,v)
    old=lev[y].setdefault(k,item)
    if old!=item:conflict[y].add(k)
    elif old is not item:exact[y]+=1
for y in years:
    assert set(lev[y])==set(rain_parent['levs'][str(y)]['l'])
    for k in conflict[y]:del lev[y][k]

ns=rain_parent['ns']; by_ns=rain_parent['by_ns']; data={}; counts={}
for y in years:
    day0,_=season(y); start=ns(day0); step=600*10**9
    ans=[]; expected=rain_parent['data'][y]['complete_all_lags']; old_level=set(rain_parent['levs'][str(y)]['l']); before=0
    rain={k:by_ns[start+k*step] for k in range(17712) if start+k*step in by_ns
          and math.isfinite(by_ns[start+k*step]) and by_ns[start+k*step]>=0}
    for k in range(5,17711):
        if not (10*k in old_level and 10*k+10 in old_level):continue
        # Three consecutive 30-minute windows require the five end labels t,...,t-40.
        if not all(k-i in rain for i in range(5)):continue
        before+=1
        if any(10*(k-d) not in lev[y] for d in (-1,0,1,2)):continue
        f,l0,l1,l2=(lev[y][10*(k-d)][1] for d in (-1,0,1,2))
        r=[sum(rain[k-lag-j] for j in range(3)) for lag in range(3)]
        ans.append([k//144, f-l0, l0, l0-l1, l1-l2, *r])
    assert before==expected
    data[y]=np.array(ans,dtype=np.float64)
    counts[y]={'common_before_history':before,'matched':len(ans),'wet':sum(a[6]>0 for a in ans),
               'exact_duplicate_rows':exact[y],'conflict_minutes_removed':len(conflict[y])}

def fit(train,test,cols):
    x=train[:,cols]; obs=train[:,1]
    mu=x.mean(axis=0); sd=x.std(axis=0); sd=np.where(sd==0,1,sd)
    a=(x-mu)/sd; b=(test[:,cols]-mu)/sd
    yc=obs-obs.mean(); n,p=a.shape
    w=np.linalg.solve((a.T@a)/n+0.001*np.eye(p),(a.T@yc)/n)
    pred=obs.mean()+b@w
    # Independent augmented least squares with an explicit free intercept.
    m=np.column_stack((np.ones(n),a)); pen=np.column_stack((np.zeros(p),np.eye(p)*np.sqrt(0.001*n)))
    beta=np.linalg.lstsq(np.vstack((m,pen)),np.r_[obs,np.zeros(p)],rcond=None)[0]
    alt=np.column_stack((np.ones(len(b)),b))@beta
    diff=float(np.max(np.abs(pred-alt)))
    assert diff<1e-9
    return pred,diff

fits={}; blocks=[]; diffs=[]
for y,past in [(2017,(2016,)),(2019,(2016,2017))]:
    tr=np.vstack([data[z] for z in past]); te=data[y]
    assert len(te)>0
    outcome=te[:,1]; wet=te[:,6]>0
    models={'persistence':np.zeros(len(te))}
    for name,cols in [('level_only',[2,3,4]),('rain_0min',[2,3,4,5]),
                      ('rain_10min',[2,3,4,6]),('rain_20min',[2,3,4,7])]:
        models[name],d=fit(tr,te,cols);diffs.append(d)
    err={name:np.abs(pred-outcome) for name,pred in models.items()}
    mae={name:{'all':float(e.mean()),'wet':float(e[wet].mean())} for name,e in err.items()}
    delta=err['rain_10min']-err['level_only']
    assert abs(float(delta.mean())-math.fsum(map(float,delta))/len(te))<1e-12
    period=te[:,0].astype(int)//7
    totals=np.bincount(period,weights=delta,minlength=18); nsizes=np.bincount(period,minlength=18)
    assert len(totals)==18 and nsizes.sum()==len(te) and np.any(nsizes>0)
    blocks.append((totals,nsizes))
    fits[y]={'training_years':list(past),'train_rows':len(tr),'test_rows':len(te),'wet_test_rows':int(wet.sum()),
             'mae_cm':mae,'primary_rain_minus_level_cm':float(delta.mean()),
             'primary_wet_rain_minus_level_cm':float(delta[wet].mean()),'calendar_blocks':18,'empty_calendar_blocks':int((nsizes==0).sum()),
             'block_negative_delta_count':int((totals<0).sum())}
rng=np.random.Generator(np.random.PCG64(612))
means=[]
for totals,nsizes in blocks:
    idx=rng.integers(0,len(totals),size=(2000,len(totals)))
    assert np.all(nsizes[idx].sum(axis=1)>0)
    means.append(totals[idx].sum(axis=1)/nsizes[idx].sum(axis=1))
result={'coverage':counts,'folds':fits,
        'equal_year_primary_delta_cm':float(np.mean([f['primary_rain_minus_level_cm'] for f in fits.values()])),
        'calendar_block_percentile_95_cm':np.quantile(np.mean(means,axis=0),[.025,.975]).tolist(),
        'augmented_lstsq_max_prediction_delta_cm':max(diffs),
        'numpy':np.__version__,'scope':'archived inlet-level comparison; not live or independent across catchments'}
print(json.dumps(result,indent=2))
