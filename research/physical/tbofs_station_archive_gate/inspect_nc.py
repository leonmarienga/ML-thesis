"""Read forecast identity, coordinates and time only via libnetcdf, never zeta values."""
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

def values(n,name):
    i,dim,length=variable(n,name)
    if name not in ('ocean_time','lon_rho','lat_rho') or len(dim)!=1 or not 0<length<1500:
        raise ValueError('unexpected dimensions or numeric variable')
    out=(c_double*length)();ck(L.nc_get_var_double(n,i,out))
    return list(out),meta(n,i)

def extract(obj):
    p=Path(obj['name'])
    blob=p.read_bytes()
    assert len(blob)==obj['bytes'] and sha256(blob).hexdigest()==obj['sha256']
    n=c_int();ck(L.nc_open(str(p).encode(),0,byref(n)))
    try:
        g=meta(n,-1); z,zd,_=variable(n.value,'zeta')
        times,t=values(n.value,'ocean_time')
        assert t['units']=='seconds since 2009-01-01 00:00:00'
        start=datetime(2009,1,1)
        dc=lambda seconds:(start+timedelta(seconds=seconds)).isoformat()
        gaps=sorted(set(b-a for a,b in zip(times,times[1:])))
        lon,xx=values(n.value,'lon_rho'); lat,yy=values(n.value,'lat_rho')
        c=int(p.name.split('.')[-2][1:3]); day=p.name.split('.')[-3]
        cycle=datetime.strptime(day+str(c).zfill(2),'%Y%m%d%H')
        gauge=json.loads(Path('STATION.json').read_text())
        gy,gx=map(radians,(gauge['lat'],gauge['lng']))
        def distance(pair):
            x,y=map(radians,pair)
            return 2*6371008.8*asin(sqrt(sin((y-gy)/2)**2+cos(y)*cos(gy)*sin((x-gx)/2)**2))
        pairs=list(zip(lon,lat))
        i0=min(range(len(pairs)),key=lambda i:distance(pairs[i]))
        return {'nearest_grid_point_to_8726520':{'zero_based_index':i0,'lon_lat':pairs[i0],'separation_m':round(distance(pairs[i0]),3)},
                'name' :p.name,'nominal_cycle':cycle.isoformat(),'first_time':dc(times[0]),'last_time':dc(times[-1]),
                'lead_first_seconds':(start+timedelta(seconds=times[0])-cycle).total_seconds(),
                'lead_last_seconds':(start+timedelta(seconds=times[-1])-cycle).total_seconds(),
                'spacing_seconds':gaps,'ocean_time_n':len(times),
                'global':{k:g[k] for k in ('type','history','title','file','var_info','sta_file') if k in g},
                'zeta_dimensions':zd,'zeta_attributes':meta(n.value,z),
                'coordinate_metadata':[xx,yy],
                'station_coordinates_pairs_sha256':sha256(json.dumps(list(zip(lon,lat))).encode()).hexdigest(),
                'station_coordinates_lon_lat':pairs,'station_coordinates_n':len(lon)}
    finally:
        ck(L.nc_close(n))

archive=json.loads(Path('OBJECTS.json').read_text())
print(json.dumps([extract(o) for o in archive['downloads']],sort_keys=True,indent=2))
