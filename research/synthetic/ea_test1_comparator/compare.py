"""One prespecified matching controlled-test diagnostic, stdlib only."""
from decimal import Decimal as D
import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
A=Path(sys.argv[1])
B=Path(sys.argv[2])
C=Path(sys.argv[3])

def require(x,m):
    if not x: raise ValueError(m)

def sha(b): return hashlib.sha256(b).hexdigest()

def gitblob(b): return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()

def verified_zip(p,h):
    require(sha(p.read_bytes())==h,'archive fingerprint mismatch')
    z=zipfile.ZipFile(p)
    require(len(z.namelist())==len(set(z.namelist())),'ambiguous ZIP members')
    listed={}
    for line in z.read('SHA256SUMS').decode().splitlines():
        h,n=line.split(maxsplit=1)
        require(n not in listed and sha(z.read(n))==h,'zip member fingerprint mismatch '+n)
        listed[n]=h
    require(set(listed)==set(z.namelist())-{'SHA256SUMS','README.txt'},'manifest coverage')
    return z,len(listed)

def raster(b):
    a=b.decode().splitlines()
    headers={r.split()[0].lower():D(r.split()[1]) for r in a[:6]}
    rows=[[D(x) for x in r.split()] for r in a[6:] if r.strip()]
    require([headers[f] for f in ('ncols','nrows','xllcorner','yllcorner','cellsize')]==[70,10,0,0,10]
            and len(rows)==10 and all(len(r)==70 for r in rows),'grid mismatch')
    return rows

def main():
    lock={'PROTOCOL.md':'97e5ca810c06702ba03d7e76c8b1673b4b14e665d986f9c6b919726bf557b39f',
          'SCORING.md':'55fa6a64aaef166852ebae40577338d22f3673b8fac38ee3c22520233ccca963'}
    require(all(sha(Path(__file__).with_name(f).read_bytes())==h for f,h in lock.items()),'protocol changed')
    m,mc=verified_zip(A/'model.zip','683dcc8b9dcda0ab160e92c4b273deeac031b1c5560330d5891647c4bb83b59f')
    o,oc=verified_zip(A/'fv1.zip','d8eeb58b344c4327d4b34afd4bd5b5c18d0b95e25dc22144290e14ea9a683a2f')
    require(gitblob((A/'manifest.json').read_bytes())=='258b43d22f6c4d99d97386e0bf7d6319b88c1616'
            and gitblob((A/'curve.json').read_bytes())=='f9d07ef96250866088258909514db64143a313b6','pinned repository fixture changed')
    src=json.loads((A/'manifest.json').read_bytes())['inputs'][0]
    require(sha(C.read_bytes())==src['source']['archive_sha256'],'EA source archive mismatch')
    with zipfile.ZipFile(C) as c:
        inner,item=src['source']['members']
        with zipfile.ZipFile(io.BytesIO(c.read(inner))) as z:
            require(sha(z.read(item))==src['sha256'],'EA source DEM mismatch')
    dem=raster(m.read('model/c.dem'))
    ours=[D(v) for v in (B/'bed-10.txt').read_text().splitlines()[1].split()]
    require(all(row==ours for row in dem) and dem==raster(o.read('model/native/res/c.dem')),
            'effective grid terrain changed')
    require(m.read('model/c.bci').split()==[b'W',b'0',b'100',b'HVAR',b'west'],'boundary edges')
    bdy=m.read('model/c.bdy').decode().splitlines()
    knots=[(D(t),D(h)) for h,t in (r.split() for r in bdy[3:])]
    require(bdy[1:3]==['west','6 seconds'] and knots==[(0,D('9.7')),(300,D('9.7')),
      (3600,D('10.35')),(39600,D('10.35')),(43200,D('9.7')),(72000,D('9.7'))],'boundary knots')
    require(m.read('model/c.stage').split()==[b'2',b'400',b'50',b'600',b'50'],'probe mismatches')
    par=set(m.read('model/c.par').decode().splitlines())
    require({'sim_time 72000','massint 60','fpfric 0.03','fv1','startfile c.start'}.issubset(par),'solver parameters')
    require(all(abs(h-max(0,D('9.7')-z))<=D('0.00000001')
                for row,hr in zip(dem,raster(m.read('model/c.start'))) for z,h in zip(row,hr)),'initial depth')
    stage=o.read('model/native/res/c.stage').decode().splitlines()
    curves=json.loads((A/'curve.json').read_text(),parse_float=D)['net']['probes']
    st={}
    for line in stage[8:]:
        if line.strip():
            t,p1,p2=map(D,line.split())
            require(t not in st and min(p1,p2)>=0,'bad native observation')
            st[t]=(p1,p2)
    require(set(st)==set(range(0,72001,60)),'not all exact native minute keys')
    for i,probe in enumerate(['P1','P2']):
        g=curves[probe]
        require(g['t']==list(range(0,72001,3600)),'pinned hourly trace times')
        col=40+20*i
        require(stage[3+i].split()==[str(i+1),f'{400+200*i}.0000','50.0000',f'{dem[5][col]:.4f}'],'native probe bed mismatch')
        for k,t in enumerate(g['t']):
            frame=raster(o.read(f'model/native/res/c-{k:04}.wd'))
            west=frame[5][col-1]
            east=frame[5][col]
            require(abs(g['h'][k]-west)<=D('.000051'),'frozen web raster sample mismatch')
            require(abs(st[t][i]-east)<=D('.000051'),'native same-run probe sample mismatch')
    inp=(B/'run-10-0.5.csv').read_bytes()
    require(sha(inp)=='568b7a190140bb30b67de531f343cb6f0bafa5e07504d18cd9aafffb60ee7017','reduced output changed')
    rows={int(r['minute'])*60:r for r in csv.DictReader(inp.decode().splitlines())}
    require(set(rows)==set(st),'reduced clock changed')
    out={}
    for i,x in enumerate((400,600)):
        col=x//10
        level=dem[5][col]
        rw,fw,errors=[],[],[]
        for t,r in sorted(rows.items()):
            rd,fd=D(r[f'point{x}_depth_m']),st[t][i]
            if rd>=D('.001'): rw.append(t)
            if fd>=D('.001'): fw.append(t)
            if rd>=D('.001') and fd>=D('.001'):
                errors.append((t,D(r[f'point{x}_stage_m'])-(level+fd)))
        mx=max(abs(e) for _,e in errors)
        require(errors[-1][0]==72000,'final not jointly wet')
        out[str(x)]={'reduced_first_min':rw[0]//60,'fv1_first_min':fw[0]//60,
                     'reduced_wet_minutes':len(rw),'fv1_wet_minutes':len(fw),'joint_wet_minutes':len(errors),
                     'joint_mae_m':str(sum(abs(e) for _,e in errors)/len(errors)),
                     'joint_max_abs_m':str(mx),'joint_max_first_min':next(t//60 for t,e in errors if abs(e)==mx),
                     'final_signed_reduced_minus_fv1_m':str(errors[-1][1])}
    print(json.dumps({'probes':out,'source_terrain_sha256':src['sha256'],'model_zip_members_hashed':mc,
          'output_zip_members_hashed':oc,'web_hourly_depth_agreements_west':42,
          'native_hourly_depth_agreements_east':42,'minute_pairs_checked_per_probe':len(st)},indent=2,sort_keys=True))

if __name__=='__main__': main()
