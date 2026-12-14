from html.parser import HTMLParser
from pathlib import Path
from decimal import Decimal as D
import json
import sys

class Cells(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows=[]; self.row=None; self.cell=None
    def handle_starttag(self, tag, attrs):
        if tag=='tr': self.row=[]
        if tag=='td' and self.row is not None: self.cell=[]
    def handle_data(self, data):
        if self.cell is not None: self.cell.append(data)
    def handle_endtag(self, tag):
        if tag=='td' and self.cell is not None:
            self.row.append(''.join(self.cell).strip()); self.cell=None
        if tag=='tr' and self.row is not None:
            if self.row: self.rows.append(self.row)
            self.row=None

def extract(html):
    p=Cells()
    p.feed(html)
    rows=[]
    for r in p.rows:
        if len(r)!=7 or not r[0].isdigit(): continue
        assert r[:3]==['6','7/24/2022','02:28'], r
        t,q,v,c=r[3:]
        rows.append((int(t),D(q),D(v),c))
    return rows

def calc(rows):
    assert len(rows)>1 and rows[0][0]==0
    assert all(q.is_finite() and v.is_finite() and q>=0 and v>=0 for _,q,v,_ in rows)
    lp=rp=err=D(0)
    decreases=[]
    intervals=[]
    for (a,x,v,_),(b,y,w,_) in zip(rows,rows[1:]):
        assert b>a
        intervals.append(b-a)
        lp+=x*(b-a)/60; rp+=y*(b-a)/60
        err=max(err,abs((lp+rp)/2-w))
        if w<v: decreases.append(v-w)
    peak=max(rows,key=lambda z:z[1])
    fmt=lambda x: format(x,'.10f')
    return {'n':len(rows),'last_elapsed_min':rows[-1][0],'max_gap_minutes':max(intervals),
      'peak_elapsed_min':peak[0],'peak_inches_per_hour':str(peak[1]),'final_accumulated_inches':str(rows[-1][2]),
      'left_inches':fmt(lp),'right_inches':fmt(rp),'trapezoids_inches':fmt((lp+rp)/2),
      'max_absolute_accum_discrepancy_inches':fmt(err),'accum_decreases':len(decreases),
      'max_decrease_inches':fmt(max(decreases,default=D(0))),
      'codes':{c:sum(r[3]==c for r in rows) for c in sorted({r[3] for r in rows})}}

if __name__=='__main__':
    if sys.argv[1]=='--self-test':
        html='<table>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in ('6','7/24/2022','02:28',*r))+'</tr>' for r in [(0,'0','0','0'),(2,'1.2','0.02','0'),(5,'0','0.05','1')])+'</table>'
        rows=extract(html)
        summary=calc(rows)
        assert summary['trapezoids_inches']=='0.0500000000' and summary['max_gap_minutes']==3
        try: calc(rows+[rows[-1]])
        except AssertionError: pass
        else: raise RuntimeError('accepted duplicate breakpoint')
        print('Irregular-minute integration and duplicate rejection passed.')
    else:
        print(json.dumps(calc(extract(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
