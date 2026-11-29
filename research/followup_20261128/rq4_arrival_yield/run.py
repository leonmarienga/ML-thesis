from pathlib import Path
import argparse, ast, dataclasses, hashlib, json, platform, sys, types
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import linprog, brentq

BASE=Path(__file__).resolve().parent
S=BASE/"sources"
PIN="b0b6edb229d112dd6d11896a512bf1112414e4f6"
POLICIES=("efficiency","vulnerability","maxmin")
SHOCKS=(0.,.10,.25)
METRICS=("overall","high_vulnerability","least_served")
OTHER=("unfilled_units","stage1_sent","stage2_sent")
SEEDS=["held_demand","plan_demand","held_network","plan_network"]
TIE=1e-9

def git_hash(b): return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()

def select(file, names, deps):
    tree=ast.parse((S/file).read_text())
    nodes=[]; found=set()
    for n in tree.body:
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)): matched={n.name}&names
        elif isinstance(n,ast.Assign):
            matched={x.id for x in ast.walk(n.targets[0]) if isinstance(x,ast.Name)}&names
        else: continue
        if matched: nodes.append(n);found.update(matched)
    assert found==names,(found,names)
    mod=types.ModuleType(file.removesuffix(".py")); mod.__dict__.update(deps)
    sys.modules[mod.__name__]=mod
    exec(compile(ast.Module(body=nodes,type_ignores=[]),file,"exec"),mod.__dict__)
    return mod

def code():
    from scipy.special import expit,logit
    sn=set("HOUSEHOLDS VULNERABILITY SUSCEPTIBILITY WEIGHT HIGH DRAWS FAMILIES ANCHORS demand scenario_inputs".split())
    s=select("thesis_service_scenarios.py",sn,dict(np=np,expit=expit,logit=logit,brentq=brentq))
    tn=set(("CARGO VOLUME SERVICES ZONES SIZE FUTURES STOCK_MATRIX ROUTE_MATRIX VOLUME_ROW VULNERABILITY_WEIGHT "
            "Stage stage proportional limits constraints bounds solve dispatch verify world").split())
    return select("thesis_transport_pareto.py",tn,dict(np=np,linprog=linprog,dataclass=dataclasses.dataclass,
                **{k:getattr(s,k) for k in ["ANCHORS","FAMILIES","HIGH","VULNERABILITY","scenario_inputs"]}))

def scores(high,need,s1,s2):
    n=need.sum(axis=0); s=(s1+s2).sum(axis=0)
    assert (n>0).all()
    ratio=s/n
    worst=float(ratio.min())
    z=tuple(np.flatnonzero(abs(worst-ratio)<=TIE))
    return (float(s.sum()/n.sum()),float(s[high].sum()/n[high].sum()),worst,float(n.sum()-s.sum()),z)

def main(out):
    assert sha((BASE/"PROTOCOL.md").read_bytes())==(BASE/"PROTOCOL.sha256").read_text().split()[0]
    manifest=json.loads((S/"MANIFEST.json").read_text())
    assert len(manifest)==7
    for f in manifest:
        assert f["ref"]==PIN
        b=(S/f["filename"]).read_bytes(); assert git_hash(b)==f["sha"],f["filename"]
        f["sha256"]=sha(b)
    t=code()
    assert np.flatnonzero(t.HIGH).tolist()==[5,6,7]
    source=pd.read_csv(S/"scenario_registry.csv")
    archived=pd.read_csv(S/"case_metrics.csv")
    key_cols=["phase","family","case","regime"]
    assert len(archived)==48*89 and len(source)==48 and source.groupby(["phase","family"]).size().eq(12).all()
    assert len(set(source[SEEDS].to_numpy().ravel()))==192
    ab=archived[archived.policy.isin(POLICIES)&archived.floor.eq(0)].set_index([*key_cols,"policy"])
    assert len(ab)==144 and ab.index.is_unique
    cases=[]; cells=[]; checks=[]
    # First materialize the exact no-shock decision attempts for all scenarios. No shocks enter reconstruction.
    for a in source.itertuples(index=False):
        key={k:getattr(a,k) for k in key_cols}; seed=[int(getattr(a,k)) for k in SEEDS]
        shelter,initial,obs,planning=t.world(a.phase,a.family,a.case,a.stock_ratio,seed,a.regime)
        assert shelter==a.shelter and (obs.routes==0).sum()==a.closed_stage2_routes and len(planning)==4
        for p in POLICIES:
            x=t.dispatch(initial,p,0.); sv1=t.verify(initial,x,0.)
            carry=np.maximum(0.,initial.inlet-x.sum(axis=1))
            live=t.Stage(obs.need,obs.inlet+carry,obs.routes,obs.arrival,obs.storage)
            y=t.dispatch(live,p,0.); sv2=t.verify(live,y,0.)
            val=scores(t.HIGH,initial.need+live.need,sv1,sv2)
            orig=ab.loc[(*key.values(),p)]
            want=dict(zip((*METRICS,*OTHER),(*val[:4],float(x.sum()),float(y.sum())),strict=True))
            dif={k:abs(v-float(orig[k])) for k,v in want.items()}
            assert all(dif[k]<=1e-7 for k in METRICS) and all(dif[k]<=1e-4 for k in OTHER),(key,p,dif)
            checks.append({**key,"policy":p,**{k+"_absolute_error":d for k,d in dif.items()}})
            cases.append((key,p,((initial,x),(live,y)),val))
    # The archived baseline verified in all worlds; the cases are now read-only for stress processing.
    results=[]
    for key,p,legs,base in cases:
        for stage,x in legs:
            for v in (stage.need,stage.inlet,stage.routes,stage.arrival,x): v.setflags(write=False)
        need=legs[0][0].need+legs[1][0].need
        for delta in SHOCKS:
            def change(leg):
                st,x=leg
                yield_=np.where(t.HIGH[None,:],st.arrival*(1-delta),st.arrival)
                return yield_*x
            s1,s2=map(change,legs)
            outcome=scores(t.HIGH,need,s1,s2)
            assert abs(outcome[1]-(1-delta)*base[1])<1e-12
            assert abs((base[0]-outcome[0])-delta*base[1]*need[:,t.HIGH].sum()/need.sum())<1e-12
            assert outcome[2]<=base[2]+1e-12
            results.append({**key,"policy":p,"shock_fraction":delta,
                **dict(zip((*METRICS,"unfilled_units"),outcome[:4],strict=True)),
                **{k+"_delta_pp":100*(v-b) for k,v,b in zip(METRICS,outcome,base)},
                "worst_zones":",".join(map(str,outcome[4])),"baseline_worst_zones":",".join(map(str,base[4])),
                "worst_zone_set_changed":outcome[4]!=base[4],
                "stage1_sent":float(legs[0][1].sum()),"stage2_sent":float(legs[1][1].sum())})
        for j,(st,x) in enumerate(legs,1):
            for service in range(t.SERVICES):
                for zone in range(t.ZONES):
                    base_s=st.arrival[service,zone]*x[service,zone]
                    cells.append({**key,"policy":p,"stage":j,"service":service,"zone":zone,"high_zone":bool(t.HIGH[zone]),
                       "need":st.need[service,zone],"fixed_sent":x[service,zone],"baseline_yield":st.arrival[service,zone],
                       "delivered_baseline":base_s,"delivered_10pct":base_s*(.90 if t.HIGH[zone] else 1),
                       "delivered_25pct":base_s*(.75 if t.HIGH[zone] else 1)})
    a=pd.DataFrame(results); assert len(a)==432 and len(cells)==11520
    idx=source.set_index(key_cols).index
    assert idx.is_unique
    strata=source.groupby(["phase","family"],sort=False).indices
    rng=np.random.default_rng(84329)
    sample=np.concatenate([rng.choice(ix,(2000,len(ix))) for ix in strata.values()],axis=1)
    pooled=[]
    for (p,h),f in a.groupby(["policy","shock_fraction"]):
        v=f.set_index(key_cols).reindex(idx)["least_served_delta_pp"].to_numpy()
        lo,hi=np.quantile(v[sample].mean(1),[.025,.975])
        pooled.append({"policy":p,"shock_fraction":h,"least_delta_lower_95_pp":lo,"least_delta_upper_95_pp":hi})
    pooled=pd.DataFrame(pooled)
    metrics=[*METRICS,*[k+"_delta_pp" for k in METRICS]]
    m=pd.concat([a,a.assign(regime="all")]).groupby(["regime","policy","shock_fraction"],sort=True)
    m=m.agg(worlds=("case","size"),least_zone_set_switches=("worst_zone_set_changed","sum"),
            **{x:(x,"mean") for x in metrics}).reset_index()
    m=m.merge(pooled,on=["policy","shock_fraction"],how="left")
    m.loc[m.regime!="all",["least_delta_lower_95_pp","least_delta_upper_95_pp"]]=np.nan
    ranks=[]
    for (r,h),sub in m.groupby(["regime","shock_fraction"]):
        for metric in METRICS:
            order=sorted(zip(sub[metric],sub.policy),key=lambda z:(-z[0],z[1]))
            groups=[]
            for mean,p in order:
                if groups and abs(groups[-1][0]-mean)<=TIE: groups[-1][1].append(p)
                else: groups.append((mean,[p]))
            ranks.append({"regime":r,"shock_fraction":h,"metric":metric,
                          "ranking":" > ".join(" = ".join(sorted(p)) for _,p in groups)})
    r=pd.DataFrame(ranks)
    base=r[r.shock_fraction.eq(0)][["regime","metric","ranking"]].rename(columns={"ranking":"baseline_ranking"})
    r=r.merge(base,on=["regime","metric"]); r["ranking_changed"]=r.ranking.ne(r.baseline_ranking)
    out.mkdir(parents=True,exist_ok=False)
    pipeline={"pinned_commit":PIN,"checks":{"all_144_archive_case_policy_baselines_match":True,
       "candidate_effect_only_after_exact_fixed_decisions":True,"all_uniform_yield_identities_pass":True,
       "funding_protected_or_participant_outcomes_read":False,"worlds":48,"policies":3},
       "observed_local_packages":{"python":platform.python_version(),"numpy":np.__version__,"pandas":pd.__version__,"scipy":scipy.__version__},
       "absolute_baseline_parity_max":pd.DataFrame(checks).select_dtypes("number").drop(columns="case").max().to_dict(),
       "inputs":manifest}
    for name,frame in zip(["cases","cell_evidence","baseline_parity","regime_summary","rankings"],[a,pd.DataFrame(cells),pd.DataFrame(checks),m,r],strict=True):
        frame.to_csv(out/(name+".csv"),index=False,float_format="%.16g",lineterminator="\n")
    (out/"summary.json").write_text(json.dumps(pipeline,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("out",type=Path);a=p.parse_args();main(a.out)
