"""EPA SWMM paired antecedent-state fixture. Only sampled S1 runoff is scored."""
from datetime import datetime, timedelta
import json
from pathlib import Path
import re
import subprocess
import sys

TEMPLATE = "[TITLE]\nFictional antecedent-state fixture {name}; no actual site\n[OPTIONS]\nFLOW_UNITS LPS\nINFILTRATION HORTON\nFLOW_ROUTING DYNWAVE\nSTART_DATE 01/01/2000\nSTART_TIME 00:00:00\nREPORT_START_DATE 01/03/2000\nREPORT_START_TIME 00:00:00\nEND_DATE 01/03/2000\nEND_TIME 04:00:00\nDRY_DAYS 0\nREPORT_STEP 00:01:00\nWET_STEP 00:00:{wet:02d}\nDRY_STEP 00:05:00\nROUTING_STEP 00:00:{route:02d}\nVARIABLE_STEP 0\nALLOW_PONDING NO\nTHREADS 1\n\n[EVAPORATION]\nCONSTANT 0.0\n\n[RAINGAGES]\nRG INTENSITY 0:05 1.0 TIMESERIES STORM\n\n[SUBCATCHMENTS]\nS1 RG J1 1.0 {imperv} 125.0 1.0 0\n\n[SUBAREAS]\nS1 0.035 0.035 0 0 100 OUTLET 100\n\n[INFILTRATION]\nS1 55 6 4 {days} 0\n\n[JUNCTIONS]\nJ1 10 2 0 0 0\n\n[OUTFALLS]\nOF 9 FREE NO\n\n[CONDUITS]\nC1 J1 OF 100 0.013 0 0 0 0\n\n[XSECTIONS]\nC1 CIRCULAR 1 0 0 0 1\n\n[TIMESERIES]\n{rain}\n\n[REPORT]\nINPUT NO\nCONTROLS NO\nSUBCATCHMENTS ALL\nNODES ALL\nLINKS ALL\n"
SETTINGS = {'horton_day1':(0,1),'horton_day7':(0,7),'impervious':(100,1)}
STEPS = {'fine':(15,1),'coarse':(30,5)}
GAPS = {'none':None,'half_hour':30,'six_hours':360,'day':1440}
P = datetime(2000,1,3)


def fill(setting, gap, use_probe, grid):
    imperv,days = SETTINGS[setting]
    wet,route = STEPS[grid]
    span = GAPS[gap]
    rain = []
    for i in range(0, 52*60+5, 5):
        t = datetime(2000,1,1)+timedelta(minutes=i)
        v = (36 if use_probe and P<=t<P+timedelta(minutes=30) else 0)
        if span is not None and P-timedelta(minutes=span+30)<=t<P-timedelta(minutes=span):
            assert v == 0
            v = 40
        rain.append((t,v))
    assert sum(x[1] for x in rain)/12 == (18 if use_probe else 0)+(20 if span is not None else 0)
    return TEMPLATE.format(name=f'{setting} {gap} {use_probe} {grid}',wet=wet,route=route,
        rain='\n'.join(f'STORM {d:%m/%d/%Y %H:%M} {v}' for d,v in rain),imperv=imperv,days=days)


def parse(path):
    text=path.read_text(encoding='latin1')
    assert 'VERSION 5.2 (Build 5.2.4)' in text
    assert not re.search(r'\b(?:ERROR|WARNING)\s+\d+', text)
    hid,remainder=text.split('Subcatchment Runoff Summary',1)
    match=re.search(r'Continuity Error \(%\)\s*[.]+\s+(-?\d+\.\d+)',hid.split('Runoff Quantity Continuity',1)[1])
    runoff_error=float(match[1])
    block=re.split(r'^\s*<<< Subcatchment S1 >>>\s*$',text,maxsplit=1,flags=re.M)
    if len(block)!=2:
        raise ValueError('detailed S1 table missing')
    rows=[]
    for line in block[1].split('<<<',1)[0].splitlines():
        if re.match(r'\s*01/03/2000\s+\d\d:\d\d:\d\d',line):
            cols=line.split()
            assert len(cols)==5, cols
            rows.append((cols[1],float(cols[-1])))
    expected={f'{i//60:02d}:{i%60:02d}:00' for i in range(241)}
    assert set(t for t,_ in rows) in (expected,expected-{'00:00:00'},expected-{'04:00:00'},expected-{'00:00:00','04:00:00'})
    assert len(rows)==len(set(t for t,_ in rows))
    return rows,runoff_error


def main():
    exe=Path(sys.argv[1]).resolve()
    assert subprocess.check_output([exe,'--version'],text=True).strip()=='5.2.4'
    target=Path(sys.argv[2]);target.mkdir(exist_ok=True)
    vals={}
    for setting in SETTINGS:
        for gap in GAPS:
            for probe in (False,True):
                for grid in STEPS:
                    key='_'.join((setting,gap,'probe' if probe else 'no_probe',grid))
                    paths=[target/(key+'.'+e) for e in ('inp','rpt','out')]
                    paths[0].write_text(fill(setting,gap,probe,grid),encoding='ascii')
                    subprocess.run([exe,*paths[:2]],capture_output=True,check=True)
                    series,cont=parse(paths[1])
                    assert abs(cont)<=1
                    vals[key]=(dict(series),cont,setting,gap,probe,grid)
    times=sorted(set.intersection(*(set(v[0]) for v in vals.values())))
    rows=[]
    for key,(series,cont,setting,gap,probe,grid) in vals.items():
        q=[series[t] for t in times]
        assert min(q)>=0
        if gap=='none' and not probe:
            assert max(q)==0
        rows.append(dict(id=key,setting=setting,gap=gap,probe=probe,grid=grid,
                         peak_lps=max(q),at_first_lps=q[0],trapezoidal_m3=round((sum(q)-(q[0]+q[-1])/2)*.06,6),
                         runoff_continuity_percent=cont))
    print(json.dumps(dict(common_window=[times[0],times[-1]],samples=len(times),rows=rows),indent=2))


if __name__=='__main__':
    main()
