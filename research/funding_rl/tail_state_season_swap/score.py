import hashlib, math, sys, json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import average_precision_score
pin=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(exist_ok=True)
pins={'cohort_features.csv':'319a45fc486dbf1dc07e3b7190256575cca9031144ecdac294d86b008f8b0e92',
'forward_training_roster.csv':'35348849ac607e723b9669f9ebf0275b5506952d101b230bc87cbdc4e9baa04d'}
for name,sha in pins.items(): assert hashlib.sha256((pin/name).read_bytes()).hexdigest()==sha
d=pd.read_csv(pin/'cohort_features.csv',parse_dates=['start','end','declaration'])
assert d.fyDeclared.between(2010,2024).all()
d=d[d.incidentType.ne('Biological')].copy()
assert len(d)==912 and d.disasterNumber.is_unique
roster=pd.read_csv(pin/'forward_training_roster.csv')
cats=['incidentType','declarationType','state','incident_month']
nums=['declaration_delay_days','ihProgramDeclared','iaProgramDeclared','paProgramDeclared','hmProgramDeclared']
cols=cats+nums; d[nums]=d[nums].astype(float)
assert not d[cols+['event_group','actual_band']].isna().any().any()
outs=[]; audit=[]
for yr in range(2019,2025):
    ts=d[d.fyDeclared.eq(yr)].sort_values('disasterNumber')
    train=d[d.disasterNumber.isin(roster.loc[roster.test_year.eq(yr),'disasterNumber'])].sort_values('disasterNumber')
    cut=min(ts.start.min(),ts.declaration.min())
    gate=d.fyDeclared.lt(yr)&d.end.fillna(d.start).lt(cut)&~d.event_group.isin(ts.event_group)
    assert set(d.loc[gate,'disasterNumber'])==set(train.disasterNumber)
    tr=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore',sparse_output=False),cats),('num',StandardScaler(),nums)])
    x=tr.fit_transform(train[cols]); xp=tr.transform(ts[cols])
    g=np.random.default_rng(20261217+yr); sketches=[]; reps=[]; donor_ids=[]; contexts=set()
    orig=set(map(tuple,train[cols].itertuples(index=False,name=None)))
    for _,donor in train[train.actual_band.ge(4)].iterrows():
        pool=train[train.incidentType.eq(donor.incidentType)&train.declarationType.eq(donor.declarationType)&train.event_group.ne(donor.event_group)]
        pool=pool[pool.state.ne(donor.state)|pool.incident_month.ne(donor.incident_month)].drop_duplicates(['state','incident_month'])
        take=sorted(g.choice(len(pool),size=min(3,len(pool)),replace=False))
        for j in take:
            context=pool.iloc[j]
            row=donor.copy()
            row[['state','incident_month']]=context[['state','incident_month']]
            sketches.append(row); reps.append(donor); donor_ids.append(donor.event_group); contexts.add(context.event_group)
    syn=pd.DataFrame(sketches,columns=train.columns); rep=pd.DataFrame(reps,columns=train.columns)
    assert syn.actual_band.tolist()==rep.actual_band.tolist()
    audit.append({'year':yr,'real_train':len(train),'band5_rows':int(train.actual_band.eq(4).sum()),'band6_rows':int(train.actual_band.eq(5).sum()),
      'donor_episodes_used':len(set(donor_ids)),'context_episodes_used':len(contexts),'synthetic_rows':len(syn),
      'matching_real_vector':sum(tuple(z) in orig for z in syn[cols].itertuples(index=False,name=None))})
    for name,extra in [('real',None),('repeat',rep),('swap',syn)]:
        y=train.actual_band.to_numpy()
        xx=x
        if extra is not None and len(extra): xx=np.vstack((x,tr.transform(extra[cols])));y=np.r_[y,extra.actual_band.astype(int)]
        model=LogisticRegression(C=1,solver='lbfgs',max_iter=2000,tol=1e-9).fit(xx,y)
        assert model.classes_.tolist()==list(range(6))
        pp=model.predict_proba(xp)
        for (case,label),p in zip(zip(ts.disasterNumber,ts.actual_band),pp):
            outs.append([name,yr,case,label,p.argmax(),p[4]+p[5],p[5]])
P=pd.DataFrame(outs,columns=['arm','year','case','band0','pred0','p200','p500'])
assert len(P)==1128
P.to_csv(out/'SCORES.csv',float_format='%.15g',index=False)
pd.DataFrame(audit).to_csv(out/'PROVENANCE.csv',index=False)
S=[]
for name,t in P.groupby('arm',sort=False):
    x={'arm':name}
    for band in (4,5):
        pp=t.pred0.eq(band); yy=t.band0.eq(band)
        x[f'band{band+1}_tp']=int(sum(pp&yy));x[f'band{band+1}_predicted']=int(sum(pp));x[f'band{band+1}_actual']=int(sum(yy))
    for k,y in [('p200',t.band0.ge(4)),('p500',t.band0.eq(5))]:
        x[k+'_AP']=average_precision_score(y,t[k]); hits=0;n=0
        for _,f in t.groupby('year'):
            z=f.sort_values([k,'case'],ascending=[False,True]).head(math.ceil(len(f)/10))
            n+=len(z); hits+=int(sum(y.loc[z.index]))
        x[k+'_review_hits']=hits; x[k+'_review_n']=n
    S.append(x)
pd.DataFrame(S).to_csv(out/'RESULTS.csv',float_format='%.10f',index=False)
