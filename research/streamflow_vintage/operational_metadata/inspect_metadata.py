"""Inspect coordinates and schema only; never reads discharge or other field values."""
import ctypes as C
import ctypes.util
import hashlib
import json
import sys
from pathlib import Path

lib = C.CDLL(ctypes.util.find_library("netcdf") or "libnetcdf.so.22")
I, Z, S, P = C.c_int, C.c_size_t, C.c_char_p, C.c_void_p
for name, args in {
    "nc_open": [S,I,P], "nc_close": [I], "nc_inq_nvars": [I,P],
    "nc_inq_natts": [I,P], "nc_inq_varnatts": [I,I,P],
    "nc_inq_attname": [I,I,I,P], "nc_inq_att": [I,I,S,P,P],
    "nc_get_att_text": [I,I,S,P], "nc_inq_var": [I,I,P,P,P,P,P],
    "nc_inq_dim": [I,I,P,P], "nc_get_var_int": [I,I,P],
    "nc_get_var_longlong": [I,I,P],
}.items():
    getattr(lib,name).argtypes = args
lib.nc_strerror.argtypes = [I]
lib.nc_strerror.restype = S

def call(name,*args):
    code = getattr(lib,"nc_"+name)(*args)
    if code:
        raise RuntimeError(f"{name}: {lib.nc_strerror(code).decode()}")

def attrs(n,v,count):
    result = {}
    for j in range(count):
        name=C.create_string_buffer(257)
        kind, size=I(),Z()
        call("inq_attname",n,v,j,name)
        key = name.value
        call("inq_att",n,v,key,C.byref(kind),C.byref(size))
        entry={"type_id":kind.value,"length":size.value}
        if kind.value == 2:
            b=C.create_string_buffer(size.value+1)
            call("get_att_text",n,v,key,b)
            entry["text"]=b.raw[:size.value].decode()
        result[key.decode()]=entry
    return result

def audit(path):
    raw=path.read_bytes()
    if len(raw)!=12610292 or hashlib.sha256(raw).hexdigest()!="f9909fb45a27fbe53e72f952cce893a890cd9f2498c150527012fa5390b1f443":
        raise ValueError("Pinned object length or SHA-256 mismatch")
    n,nvars,natts=I(),I(),I()
    call("open",bytes(path),0,C.byref(n))
    variables, coordinates={},{}
    try:
        call("inq_nvars",n,C.byref(nvars))
        call("inq_natts",n,C.byref(natts))
        global_attrs=attrs(n,-1,natts.value)
        for v in range(nvars.value):
            name=C.create_string_buffer(257)
            kind, dims, count = I(), I(), I()
            ids=(I*1024)()
            call("inq_var",n,v,name,C.byref(kind),C.byref(dims),ids,C.byref(count))
            key=name.value.decode()
            shape=[]
            for d in ids[:dims.value]:
                dn, ds=C.create_string_buffer(257), Z()
                call("inq_dim",n,d,dn,C.byref(ds))
                shape.append([dn.value.decode(),ds.value])
            variables[key]={"type_id":kind.value,"dimensions":shape,"attributes":attrs(n,v,count.value)}
            # Explicit coordinate-only allowlist, never read scientific fields.
            if key=="feature_id":
                if len(shape)!=1 or shape[0][0] != "feature_id" or shape[0][1] > 4000000 or kind.value!=4:
                    raise ValueError("Unexpected exact reach coordinate schema")
                vector=(I*shape[0][1])()
                call("get_var_int",n,v,vector)
                coordinates[key]={"total":len(vector),"reach":454926,"matching_zero_based_indices":[i for i,x in enumerate(vector) if x==454926]}
            elif key in {"time","reference_time"}:
                if shape not in ([],[[key,1]]) or kind.value not in {1,3,4,7,8,9,10,11}:
                    raise ValueError(f"Unexpected clock coordinate schema: {key}, {shape}")
                val=C.c_longlong()
                call("get_var_longlong",n,v,C.byref(val))
                coordinates[key]=val.value
    finally:
        call("close",n)
    if len(coordinates.get("feature_id",{}).get("matching_zero_based_indices",[]))!=1:
        raise ValueError("Reach 454926 not unique")
    return {"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"global_attributes":global_attrs,"variables":variables,"coordinates_read":coordinates,"scientific_values_read":0}

if __name__=="__main__":
    print(json.dumps(audit(Path(sys.argv[1])),indent=2,sort_keys=True))
