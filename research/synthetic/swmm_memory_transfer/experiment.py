"""Known-forcing SWMM fixture transfer, without field outcomes or held-label fitting."""
import hashlib,itertools,json,math,re,runpy,subprocess,sys
from pathlib import Path

solver,parent_file,out=map(lambda x:Path(x).resolve(),sys.argv[1:4])
assert hashlib.sha256(parent_file.read_bytes()).hexdigest()=='5028db6b04947c733c5407290594baa91bb624f629f5743fbac8f1fe42f6d710'
assert subprocess.check_output([solver,'--version'],text=True).strip()=='5.2.4'
saved=sys.argv
try:
    sys.argv=[str(parent_file),str(solver),str(out)]
    parent=runpy.run_path(str(parent_file))
finally:
    sys.argv=saved
template,read_report=parent['template'],parent['read_report']
out.mkdir(exist_ok=True)
shapes={'U':[1]*12,'M':[1]*4+[2]*4+[0]*4,'R':[0]*4+[1]*4+[2]*4,
        'P':[0]*3+[4]*3+[0]*6,'S':[3,3,0,0,0,0,2,2,2,0,0,0],
        'T':[0,2,2,0,0,0,0,2,2,2,2,0]}
geoms={'A':(65,.5,.018),'B':(100,1,.015),'C':(145,1.5,.016),
       'D':(35,.25,.025),'E':(230,2,.013)}
sets=[('train','UMRP','ABC',(16,24,32,40)),
      ('shape','ST','ABC',(20,28,36)),
      ('geometry_depth','UMRP','DE',(20,28,36)),
      ('joint','ST','DE',(20,28,36))]
grid=(.5,1,2,3,4,5,7.5,10,15,20,30)
rows=[]
for group,forms,geom,depths in sets:
    for f,g,d in itertools.product(forms,geom,depths):
        w,s,n=geoms[g]
        v=[d*a for a in shapes[f]]
        assert sum(v)/12==d
        rain='\n'.join(f'STORM 01/01/2000 {i//12:02d}:{i%12*5:02d} {q}' for i,q in enumerate(v+[0]))
        stem=out/f'{group}-{f}-{g}-{d}'
        inp,rpt,binary=[stem.with_suffix('.'+ext) for ext in ('inp','rpt','out')]
        text=template.format(name=f'{group}-{f}-{g}-{d}',wet=15,route=1,rain=rain)
        assert text.count('S1 RG J1 1.0 100.0 100.0 1.0 0')==1 and text.count('S1 0.015 0.150')==1
        text=text.replace('S1 RG J1 1.0 100.0 100.0 1.0 0',f'S1 RG J1 1.0 100.0 {w} {s} 0')
        text=text.replace('S1 0.015 0.150',f'S1 {n} 0.150')
        inp.write_text(text,encoding='ascii')
        subprocess.run([solver,inp,rpt,binary],capture_output=True,check=True)
        q=read_report(rpt)
        assert q['printed_precip_mm']==d and abs(q['runoff_continuity_percent'])<=1 and not q['warnings']
        assert q['runon_mm']==q['evap_mm']==q['infil_mm']==0
        hyd=rpt.read_text(encoding='latin1').split('Runoff Quantity Continuity',1)[1].split('Flow Routing Continuity',1)[0]
        def depth(label):
            m=re.search(r'^\s*'+label+r'\s+\.+\s+[-\d.]+\s+([-\d.]+)',hyd,re.M)
            assert m,label
            return float(m[1])
        surface,remaining=depth('Surface Runoff'),depth('Final Storage')
        assert abs(d-surface-remaining)<=.003+1e-10+d*abs(q['runoff_continuity_percent'])/100
        rows.append({'split':group,'shape':f,'geometry':g,'depth_mm':d,'rain_mm_h':v,
                     'target_peak_lps':q['peak_lps'],'target_runoff_mm':q['runoff_mm'],
                     'runoff_error_percent':q['runoff_continuity_percent'],
                     'swmm_surface_runoff_m3':10*surface,'swmm_end_storage_m3':10*remaining})
train=[r for r in rows if r['split']=='train']
test=[r for r in rows if r['split']!='train']
assert len(rows)==102 and len(train)==48 and len(test)==54
assert not ({tuple(r['rain_mm_h']) for r in train}&{tuple(r['rain_mm_h']) for r in test})
k=10000/3600
def memory(r,tau,scaled,volume=False):
    if scaled:
        w,s,n=geoms[r['geometry']]
        tau*=((w/100)*math.sqrt(s)*(.015/n))**(-.6)
    decay=math.exp(-5/tau)
    last=peak=outflow=inflow=0.
    for fall in r['rain_mm_h']+[0]*36:
        rain=fall*k
        current=decay*last+(1-decay)*rain
        integ=(300*rain+60*tau*(last-current))/1000
        assert integ>=-1e-12
        outflow+=integ;inflow+=300*rain/1000
        peak=max(peak,current)
        last=current
    stored=60*tau*last/1000
    assert abs(inflow-outflow-stored)<1e-9
    return (peak,outflow,stored) if volume else peak
def target(r):
    return r['target_peak_lps']
def peak(r):
    return max(r['rain_mm_h'])*k
def train_mae(p):
    return math.fsum(abs(p(r)-target(r)) for r in train)/len(train)
gain=math.fsum(peak(r)*target(r) for r in train)/math.fsum(peak(r)**2 for r in train)
curves={key:[train_mae(lambda r:memory(r,t,s)) for t in grid] for key,s in [('shared',False),('scaled',True)]}
taus={key:grid[min(range(len(grid)),key=lambda i:vec[i])] for key,vec in curves.items()}
for r in rows:
    shared=memory(r,taus['shared'],False,True);scaled=memory(r,taus['scaled'],True,True)
    r['pred_lps']={'rain_mean':r['depth_mm']*k,'rain_max':peak(r),'calibrated_max':peak(r)*gain,
                   'shared':shared[0],'scaled':scaled[0]}
    r['memory_volume_m3']={'shared_out':shared[1],'shared_end_storage':shared[2],
                           'scaled_out':scaled[1],'scaled_end_storage':scaled[2]}
def metrics(rs):
    ans={}
    for arm in rows[0]['pred_lps']:
        errors=[abs(r['pred_lps'][arm]-target(r)) for r in rs]
        ans[arm]={'mae_lps':math.fsum(errors)/len(errors),'max_abs_error_lps':max(errors)}
    return ans
report={'parameters':{'geometry':geoms,'tau_grid_min':grid,'train_mae_grid':curves,
                      'selected_tau_min':taus,'peak_multiplier':gain},
        'counts':{part:sum(r['split']==part for r in rows) for part,*_ in sets},
        'metrics':{part:metrics([r for r in rows if r['split']==part]) for part,*_ in sets},
        'joint_by_geometry':{g:metrics([r for r in rows if r['split']=='joint' and r['geometry']==g]) for g in 'DE'},
        'max_abs_reported_runoff_continuity_pct':max(abs(r['runoff_error_percent']) for r in rows),
        'rows':rows}
print(json.dumps(report,separators=(',',':'),allow_nan=False))
