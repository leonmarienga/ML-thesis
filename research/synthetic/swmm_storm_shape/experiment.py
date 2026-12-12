"""Generate locked synthetic SWMM inputs and return parsed, scoped report summaries."""
import json,re,subprocess,sys
from pathlib import Path

exe,out=map(lambda p:Path(p).resolve(),sys.argv[1:3])
out.mkdir(exist_ok=True)
ramp=list(range(2,47,4))
shapes={'uniform':[24]*12,'rising':ramp,'falling':ramp[::-1],
        'early_pulse':[96]*3+[0]*9,'late_pulse':[0]*9+[96]*3,
        'split_pulse_held':[96,96]+[0]*9+[96],'dry':[0]*12}
template="""[TITLE]
Fictional RQ2 fixture {name}; no actual site
[OPTIONS]
FLOW_UNITS LPS
INFILTRATION HORTON
FLOW_ROUTING DYNWAVE
START_DATE 01/01/2000
START_TIME 00:00:00
REPORT_START_DATE 01/01/2000
REPORT_START_TIME 00:00:00
END_DATE 01/01/2000
END_TIME 04:00:00
DRY_DAYS 0
REPORT_STEP 00:01:00
WET_STEP 00:00:{wet:02d}
DRY_STEP 00:05:00
ROUTING_STEP 00:00:{route:02d}
VARIABLE_STEP 0
ALLOW_PONDING NO
THREADS 1

[EVAPORATION]
CONSTANT 0.0

[RAINGAGES]
RG INTENSITY 0:05 1.0 TIMESERIES STORM

[SUBCATCHMENTS]
S1 RG J1 1.0 100.0 100.0 1.0 0

[SUBAREAS]
S1 0.015 0.150 0 0 100 OUTLET 100

[INFILTRATION]
S1 0 0 4 7 0

[JUNCTIONS]
J1 10 2 0 0 0

[OUTFALLS]
OF 9 FREE NO

[CONDUITS]
C1 J1 OF 100 0.013 0 0 0 0

[XSECTIONS]
C1 CIRCULAR 1 0 0 0 1

[TIMESERIES]
{rain}

[REPORT]
INPUT NO
CONTROLS NO
SUBCATCHMENTS ALL
NODES ALL
LINKS ALL
"""

def read_report(p):
    text=p.read_text(encoding='latin1')
    assert 'VERSION 5.2 (Build 5.2.4)' in text and not re.search(r'\bERROR\s+\d+',text)
    hyd,tail=text.split('Subcatchment Runoff Summary',1)
    vals=next(line.split()[1:] for line in tail.splitlines() if line.split()[:1]==['S1'])
    assert len(vals)==10
    v=list(map(float,vals))
    def cont(label):
        s=hyd.split(label,1)[1]
        m=re.search(r'Continuity Error \(%\)\s*[.]+\s+(-?\d+\.\d+)',s)
        assert m
        return float(m[1])
    return dict(printed_precip_mm=v[0],runon_mm=v[1],evap_mm=v[2],infil_mm=v[3],
                runoff_mm=v[6],peak_lps=v[8],runoff_coefficient=v[9],
                runoff_continuity_percent=cont('Runoff Quantity Continuity'),
                routing_continuity_percent=cont('Flow Routing Continuity'),
                warnings=re.findall(r'^\s*(WARNING \d+[^\r\n]*)',text,re.M))

def run():
    assert subprocess.check_output([exe,'--version'],text=True).strip()=='5.2.4'
    results={}
    for name,profile in shapes.items():
        result={'input_mm':sum(profile)/12,'gross_m3':10*sum(profile)/12,'mean_rain_proxy_lps':10000*sum(profile)/12/3600}
        assert len(profile)==12 and sum(profile)==(0 if name=='dry' else 288)
        rain='\n'.join(f'STORM 01/01/2000 {i//12:02d}:{i%12*5:02d} {v}' for i,v in enumerate(profile+[0]))
        for label,wet,route in [('reference',30,5),('fine',15,1)]:
            stem=out/f'{name}-{label}'
            inp,rpt,binary=[stem.with_suffix('.'+ext) for ext in ('inp','rpt','out')]
            inp.write_text(template.format(name=name,wet=wet,route=route,rain=rain),encoding='ascii')
            proc=subprocess.run([exe,inp,rpt,binary],capture_output=True,text=True,check=True)
            result[label]=read_report(rpt)
        a,b=result['reference'],result['fine']
        delta=abs(a['peak_lps']-b['peak_lps'])
        result['peak_relative_difference']=delta/b['peak_lps'] if b['peak_lps'] else (0 if delta==0 else None)
        result['solver_equivalence_gate']=bool(result['peak_relative_difference'] is not None
            and result['peak_relative_difference']<=.02 and abs(a['runoff_mm']-b['runoff_mm'])<=.24
            and max(abs(a['runoff_continuity_percent']),abs(b['runoff_continuity_percent']))<=1)
        results[name]=result
    return {'solver':'EPA SWMM 5.2.4 (7952ca837988b1c32f791812eccc9fd64547e093)','cases':results}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
