"""Run the predeclared synthetic demand-reporting sensitivity on pinned Batch 14 worlds."""
from pathlib import Path
import argparse,hashlib,sys,dataclasses, itertools, json
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('frozen',type=Path); p.add_argument('out',type=Path)
a=p.parse_args()
P=a.frozen
data=P/'research/continuous/transport_pareto/results'
for f,h in {
    P/'analysis/thesis_transport_pareto.py':'1d0710838a9d630682176bca0481a5392c4a6bd304d025c76bfce22b9e2ccbee',
    P/'analysis/thesis_service_scenarios.py':'b1551182fa87c293ecef36c9f512b51065201d3c98ca8f03adbd820f6a429f7f',
    data/'scenario_registry.csv':'0e79b62d0d6de6cc33032851f9ccb7f7c68e25292b9fe3abf510766beb8c7c9e',
    data/'case_metrics.csv':'96ab5f3a5d7f4f1a6f46b9d3ce3279260bdd2af9cac250946b2b5fe481802828'
}.items():
    if hashlib.sha256(f.read_bytes()).hexdigest()!=h:raise ValueError('pinned file differs: '+str(f))
sys.path.insert(0,str(P/'analysis'))
import numpy as np,pandas as pd
from scipy.stats import rankdata
from thesis_transport_pareto import world,verify,dispatch,recourse,HIGH

METHODS=[('full',0.)]+list(itertools.product(('uniform','access'),(.10,.25,.40)))
POLICIES=[('proportional',1.)]+list(itertools.product(('vulnerability','maxmin','expected'),(0.,.5,1.)))
SEEDS=('held_demand','plan_demand','held_network','plan_network')
KEYS=['phase','family','case','regime','policy','floor']
SCORES=['overall','high_vulnerability','least_served','reachable_floor']
TOL=1e-8

def report(state,kind,p):
    if kind=='full':return dataclasses.replace(state,need=state.need.copy())
    if kind=='uniform':rate=np.ones(state.routes.size)*p
    else:
        w=9-rankdata(state.routes,method='average')
        left,right=0.,.80
        for _ in range(70):
            v=(left+right)/2
            if ((np.minimum(.80,v*w)*state.need).sum()<p*state.need.sum()):left=v
            else:right=v
        rate=np.minimum(.80,w*right)
    q=state.need*(1-rate)
    assert abs(q.sum()-(1-p)*state.need.sum())<1e-7
    assert (q>=0).all() and (q<=state.need).all()
    return dataclasses.replace(state,need=q)

def score(delivered,need,reachable):
    z,d=need.sum(axis=0),delivered.sum(axis=0)
    have=z>0
    s=np.divide(d,z,out=np.full_like(d,np.nan),where=have)
    return {'overall':float(d.sum()/z.sum()),'high_vulnerability':float(d[HIGH].sum()/z[HIGH].sum()),
            'least_served':float(s[have].min()),'reachable_floor':float(s[have&reachable].min()) if (have&reachable).any() else np.nan}

def fixture():
    def lo(v,n):return min(x/y for x,y in zip(v,n))
    assert lo((7,3),(10,4))==.7 and lo((6,4),(10,4))==.6
    assert lo((7,3),(10,10))==.3 and lo((6,4),(10,10))==.4

def polarity(x):return 0 if abs(x)<=TOL else int(np.sign(x))

fixture()
rows=[]; equivalence=[]
for w in pd.read_csv(data/'scenario_registry.csv').itertuples(index=False):
    _,u,v,plan=world(w.phase,w.family,w.case,w.stock_ratio,[getattr(w,k) for k in SEEDS],w.regime)
    lat=u.need+v.need
    open_z=((u.need.sum(axis=0)>0)&(u.routes>0))|((v.need.sum(axis=0)>0)&(v.routes>0))
    for method,sev in METHODS:
        x,y=(report(s,method,sev) for s in (u,v))
        seen=x.need+y.need
        plans=[report(s,method,sev) for s in plan]
        for policy,floor in POLICIES:
            c=recourse(x,plans,policy,floor) if policy=='expected' else dispatch(x,policy,floor)
            d1=verify(x,c,floor)
            y2=dataclasses.replace(y,inlet=v.inlet+np.maximum(0,u.inlet-c.sum(axis=1)))
            e=dispatch(y2,'vulnerability' if policy=='expected' else policy,floor)
            d2=verify(y2,e,floor)
            original=d1+d2
            assert (d1<=u.need+1e-6).all() and (d2<=v.need+1e-6).all()
            true=score(original,lat,open_z)
            visible=score(np.minimum(d1,x.need)+np.minimum(d2,y.need),seen,open_z)
            row=dict(phase=w.phase,family=w.family,case=w.case,regime=w.regime,
                      policy=policy,floor=floor,mechanism=method,severity=sev,
                      missing_units=float(lat.sum()-seen.sum()),latent_units=float(lat.sum()),
                      unfilled_units=float(lat.sum()-original.sum()),stage1_sent=float(c.sum()),stage2_sent=float(e.sum()),
                      unreachable_zones=int(sum((lat.sum(axis=0)>0)&~open_z)))
            rows.append({**row,**true,**{'reported_'+k:v for k,v in visible.items()}})
df=pd.DataFrame(rows)
orig= pd.read_csv(data/'case_metrics.csv')
baseline=df[df.mechanism=='full'].merge(orig,on=KEYS,suffixes=('_new','_old'),validate='one_to_one')
assert len(baseline)==480 and len(df)==3360
errors={k:float(np.abs(baseline[k+'_new']-baseline[k+'_old']).max()) for k in [*SCORES[:3],'unfilled_units','stage1_sent','stage2_sent']}
assert max(errors.values())<=1e-6,errors
idvars=KEYS+['severity']
among=df[df.mechanism=='access'].merge(df[df.mechanism=='uniform'],on=idvars,suffixes=('_a','_u'),validate='one_to_one')
assert (np.abs(among.missing_units_a-among.missing_units_u)<1e-7).all()
for k in SCORES:among[k]=among[k+'_a']-among[k+'_u']
base_cols=['policy','floor','severity']
strata=among.groupby([*base_cols,'regime'])[SCORES].agg(['count','mean'])
strata.columns=['_'.join(x) for x in strata.columns]
results=among.groupby(base_cols)[SCORES].agg(['count','mean'])
results.columns=['_'.join(x) for x in results.columns]
top=among[(among.policy=='maxmin')&(among.floor==0.)&(among.severity==.25)]
bs=[g.reachable_floor.to_numpy() for _,g in top.groupby(['phase','family'])]
assert len(bs)==4 and all(len(g)==12 for g in bs)
rng=np.random.default_rng(8454)
samples=np.concatenate([rng.choice(g,(2000,len(g)),replace=True) for g in bs],axis=1).mean(axis=1)
counts=[]
for key,g in df.groupby(['mechanism','severity','phase','family','case','regime']):
    c=dict(reversals=0,reported_ties=0,latent_ties=0,rank_pairs=0)
    for i,j in itertools.combinations(g.itertuples(),2):
        r,l=polarity(i.reported_least_served-j.reported_least_served),polarity(i.least_served-j.least_served)
        c['rank_pairs']+=1;c['reversals']+=r*l==-1;c['reported_ties']+=r==0;c['latent_ties']+=l==0
    counts.append(dict(zip(['mechanism','severity','phase','family','case','regime'],key),**c))
cr=pd.DataFrame(counts)
a.out.mkdir(exist_ok=False,parents=True)
df.to_csv(a.out/'cases.csv',index=False,float_format='%.12g')
cr.to_csv(a.out/'paired_ranks.csv',index=False)
strata.to_csv(a.out/'strata.csv',float_format='%.12g')
results.to_csv(a.out/'contrasts.csv',float_format='%.12g')
primary={'control_error':errors,'full_control_cases':len(baseline),'rows':len(df),'primary_n':len(top),
         'primary_access_minus_uniform_reachable_floor':float(top.reachable_floor.mean()),
         'bootstrap_95':np.quantile(samples,[.025,.975]).tolist(),
         'rank_summary':cr.groupby(['mechanism','severity'])[['reversals','reported_ties','latent_ties','rank_pairs']].sum().reset_index().to_dict('records')}
(a.out/'summary.json').write_text(json.dumps(primary,indent=2,sort_keys=True)+'\n')
