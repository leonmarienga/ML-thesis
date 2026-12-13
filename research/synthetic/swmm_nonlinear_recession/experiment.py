"""Compare locked nonlinear recession and previously frozen linear models on new cases."""
import hashlib,itertools,json,math,re,runpy,subprocess,sys
from pathlib import Path

exe,parent,root=map(lambda a:Path(a).resolve(),sys.argv[1:])
assert hashlib.sha256(parent.read_bytes()).hexdigest()=='5028db6b04947c733c5407290594baa91bb624f629f5743fbac8f1fe42f6d710'
assert subprocess.check_output([exe,'--version'],text=True).strip()=='5.2.4'
saved=sys.argv
try:
    sys.argv=[str(parent),str(exe),str(root)]
    lib=runpy.run_path(str(parent))
finally:
    sys.argv=saved
template,read_report=lib['template'],lib['read_report']
area=10000
shape={'V':[0,0,1,3,1,0,1,0,2,3,1,0],'W':[2,0,0,0,1,1,1,1,0,0,2,4],
       'X':[0,4,0,2,0,0,0,2,0,4,0,0]}
geom={'F':(45,.35,.024),'G':(190,1.8,.014)}
root.mkdir(exist_ok=True)

def nl(rain,g,dt):
    w,s,n=g;c=w/area*math.sqrt(s/100)/n
    def q(h):
        assert h>=0
        return c*h**(5/3)
    h=peak=runoff=0.
    for intensity in rain+[0]*36:
        r=intensity/(3600*1000)
        for _ in range(int(300/dt)):
            old=h
            if r==0:
                h=0. if old==0 else (old**(-2/3)+(2/3)*c*dt)**(-3/2)
                runoff+=area*(old-h)
            else:
                q1=q(old)
                q2=q(old+.5*dt*(r-q1))
                q3=q(old+.5*dt*(r-q2))
                q4=q(old+dt*(r-q3))
                dq=dt*(q1+2*q2+2*q3+q4)/6
                runoff+=area*dq;h=old+r*dt-dq
            peak=max(peak,q(h)*area*1000)
    volume=area*h
    gross=sum(rain)*300*area/(3600*1000)
    assert abs(gross-runoff-volume)<1e-8
    return {'peak_lps':peak,'stored_m3':volume,'out_m3':runoff}

def linear(rain,g,scaled):
    w,s,n=g
    tau=4.*(((w/100)*math.sqrt(s)*(.015/n))**(-.6) if scaled else 1.)
    p=math.exp(-5/tau)
    q=peak=out=0.
    for i in rain+[0]*36:
        r=i*area/3600
        new=p*q+(1-p)*r
        out+=(300*r+60*tau*(q-new))/1000
        peak=max(peak,new);q=new
    z=60*tau*q/1000
    assert abs(sum(rain)*300*area/(3600*1000)-out-z)<1e-8
    return {'peak_lps':peak,'stored_m3':z,'out_m3':out}

def swmm(case,rain,geometry):
    w,s,n=geometry
    rainstr='\n'.join(f'STORM 01/01/2000 {i//12:02d}:{i%12*5:02d} {v}' for i,v in enumerate(rain+[0]))
    text=template.format(name=case,wet=15,route=1,rain=rainstr)
    assert text.count('S1 RG J1 1.0 100.0 100.0 1.0 0')==1 and text.count('S1 0.015 0.150')==1
    text=text.replace('S1 RG J1 1.0 100.0 100.0 1.0 0',f'S1 RG J1 1.0 100.0 {w} {s} 0')
    text=text.replace('S1 0.015 0.150',f'S1 {n} 0.150')
    base=root/case
    inp,rpt,binary=[base.with_suffix('.'+ext) for ext in ('inp','rpt','out')]
    inp.write_text(text,encoding='ascii')
    subprocess.run([exe,inp,rpt,binary],capture_output=True,check=True)
    q=read_report(rpt)
    hyd=rpt.read_text(encoding='latin1').split('Runoff Quantity Continuity',1)[1].split('Flow Routing Continuity',1)[0]
    def depth(label):
        m=re.search(r'^\s*'+label+r'\s+\.+\s+[-\d.]+\s+([-\d.]+)',hyd,re.M);assert m,label
        return float(m[1])
    runoff,storage=depth('Surface Runoff'),depth('Final Storage')
    assert q['printed_precip_mm']==sum(rain)/12 and not q['warnings']
    assert abs(q['runoff_continuity_percent'])<=1 and q['evap_mm']==q['infil_mm']==q['runon_mm']==0
    assert abs(q['printed_precip_mm']-runoff-storage)<=.0030000001+abs(q['runoff_continuity_percent'])*q['printed_precip_mm']/100
    return {'peak_lps':q['peak_lps'],'stored_m3':10*storage,'out_m3':10*runoff,
            'runoff_continuity_pct':q['runoff_continuity_percent']}

R=[]
for h,g,depth in itertools.product(shape,geom,(18,26,34)):
    rain=[depth*w for w in shape[h]]
    assert len(rain)==12 and sum(rain)==depth*12
    case=f'{h}-{g}-{depth}'
    s=swmm(case,rain,geom[g]);a=nl(rain,geom[g],1.); b=nl(rain,geom[g],.5)
    diff={k:abs(a[k]-b[k]) for k in a}
    assert diff['peak_lps']<=.2 and diff['stored_m3']<=.01
    R.append(dict(case=case,geometry=g,depth_mm=depth,rain_mm_h=rain,swmm=s,
                  model={'shared':linear(rain,geom[g],False),'scaled':linear(rain,geom[g],True),'nonlinear':a},
                  step_difference=diff))
def summarize(rows):
    return {arm:{k:{'mae':math.fsum(v)/len(v),'max':max(v)} for k in ('peak_lps','stored_m3')
                 for v in [[abs(r['model'][arm][k]-r['swmm'][k]) for r in rows]]}
            for arm in ('shared','scaled','nonlinear')}
j=dict(case_count=len(R),geometry=geom,errors={'all':summarize(R),**{g:summarize([r for r in R if r['geometry']==g]) for g in geom}},
       max_step_diff={k:max(r['step_difference'][k] for r in R) for k in R[0]['step_difference']},
       max_abs_swmm_continuity_pct=max(abs(r['swmm']['runoff_continuity_pct']) for r in R),rows=R)
print(json.dumps(j,separators=(',',':'),allow_nan=False))
