"""Reconcile archived forecast grid positions and datum offsets via libnetcdf."""
from ctypes import CDLL,byref,c_int,c_size_t,c_double,create_string_buffer
from datetime import datetime,timedelta
from math import radians,sin,cos,asin,sqrt
from hashlib import sha256
from pathlib import Path
import json

L=CDLL('libnetcdf.so.22')
def ck(n):
    if n != 0: raise ValueError(f'netCDF status {n}')

def meta(n,v):
    k=c_int()
    if v==-1: ck(L.nc_inq_natts(n,byref(k)))
    else: ck(L.nc_inq_varnatts(n,v,byref(k)))
    entries={}
    for i in range(k.value):
        name=create_string_buffer(257); ck(L.nc_inq_attname(n,v,i,name))
        typ=c_int();length=c_size_t();ck(L.nc_inq_att(n,v,name,byref(typ),byref(length)))
        if typ.value==2 and length.value<=10000:
            out=create_string_buffer(length.value+1)
            ck(L.nc_get_att_text(n,v,name,out));entries[name.value.decode()]=out.value.decode()
    return entries

def variable(n,name):
    i=c_int();ck(L.nc_inq_varid(n,name.encode(),byref(i)))
    nd=c_int();ck(L.nc_inq_varndims(n,i,byref(nd)))
    dims=(c_int*nd.value)(); ck(L.nc_inq_vardimid(n,i,dims))
    dim=[]; length=1
    for d in dims:
        nm=create_string_buffer(257); sz=c_size_t()
        ck(L.nc_inq_dim(n,d,nm,byref(sz)))
        dim.append([nm.value.decode(),sz.value]);length*=sz.value
    return i,dim,length

from contextlib import contextmanager
from math import hypot

@contextmanager
def open_nc(p):
    n=c_int();ck(L.nc_open(str(p).encode(),0,byref(n)))
    try: yield n.value
    finally: ck(L.nc_close(n))

WHITELIST={'longitude','latitude','lon_rho','lat_rho','mask_rho',
           'Ipos','Jpos','mllwtomsl','mhhwtomsl','navd88tomsl'}
def arr(n,name):
    assert name in WHITELIST
    i,dim,k=variable(n,name)
    assert k in (71,290*176)
    a=(c_double*k)();ck(L.nc_get_var_double(n,i,a))
    return list(a)

def digest(p,obj):
    raw=p.read_bytes()
    assert len(raw)==obj.get('size',obj.get('bytes'))
    assert sha256(raw).hexdigest()==obj['sha256']

def extract(old):
    opts=json.loads(Path('DATUM_OBJECTS.json').read_text())
    for a in opts['downloads']:
        digest(Path(a['local_name']),a)
    with open_nc(Path('tbofs.romsgrid.nc')) as g,open_nc(Path('tbofs_vdatums.nc')) as v:
        gx,gy,mask=[arr(g,k) for k in ('lon_rho','lat_rho','mask_rho')]
        vx,vy=[arr(v,k) for k in ('longitude','latitude')]
        delta=max(abs(a-b) for a,b in list(zip(gx,vx))+list(zip(gy,vy)))
        assert delta<1e-10
        datum_keys=('mllwtomsl','mhhwtomsl','navd88tomsl')
        values={k:arr(v,k) for k in datum_keys}
        da={k:meta(v,variable(v,k)[0]).get('long_name','').strip() for k in datum_keys}
        vm=meta(v,-1)
    obs=json.loads((old/'OBJECTS.json').read_text())
    results=[]
    for f in obs['downloads']:
        p=old/f['name'];digest(p,f)
        with open_nc(p) as n:
            ix,jy,x,y=[arr(n,k) for k in ('Ipos','Jpos','lon_rho','lat_rho')]
            a=meta(n,-1)
        def index(i,j,ofs):
            i,j=i-ofs,j-ofs
            assert 0<=i<175 and 0<=j<289
            ii,jj=int(i),int(j)
            return jj*176+ii,i-ii,j-jj
        def interp(arr,m,a,b):
            return (1-b)*((1-a)*arr[m]+a*arr[m+1])+b*((1-a)*arr[m+176]+a*arr[m+177])
        coords=list(zip(ix,jy,x,y))
        e={}
        for ofs in (0,1):
            raw=[]
            for i,j,lon,lat in coords:
                cell=index(i,j,ofs)
                raw.append(hypot(interp(gx,*cell)-lon,interp(gy,*cell)-lat))
            e[str(ofs)]={'match_under_1e-9_degrees':sum(t<1e-9 for t in raw),
                         'maximum_euclidean_coordinate_error_degrees':max(raw)}
        i,j,lon,lat=coords[11]
        m,ai,aj=index(i,j,0)
        assert ai==aj==0
        results.append({'name':p.name,'grid_file_attribute':a['grd_file'],
             'station_file_attribute':a['spos_file'],
             'code_dir_release_hint':a['code_dir'].split('/packages/')[-1].split('/')[0] if '/packages/' in a['code_dir'] else a['code_dir'].split('/nwpara/')[-1].split('/')[0],
             'base_comparison':e,'fractional_index_n':sum(i!=int(i) or j!=int(j) for i,j,_,_ in coords),'index0_ij':[int(ix[0]),int(jy[0])],
             'index11':{'ij_zero_based':[int(i),int(j)], 'lon_lat':[lon,lat],
                        'wet_mask':mask[m],'datum_fields_m':{k:val[m] for k,val in values.items()}}})
    return {'grid_shape_eta_xi':[290,176],'grid_vs_datum_max_axis_delta_degrees':delta,
            'datum_attributes':da,'datum_creation_attribute':vm.get('creation_date'),
            'archived_station_runs':results}

if __name__=='__main__':
    import sys
    print(json.dumps(extract(Path(sys.argv[1])),indent=2,sort_keys=True))
