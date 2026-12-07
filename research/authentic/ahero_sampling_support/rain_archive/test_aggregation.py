from pathlib import Path
from sys import argv
import numpy as np
from osgeo import gdal,osr
from aggregate import mask_data,weights,rect,score,DEG
from math import fsum
m=mask_data(Path(argv[1]))
W,N=-180,60
w=weights(m,W,N)
assert len(w)>1 and abs(fsum(w.values())-2956.091057465)<1e-6
srs=osr.SpatialReference();srs.ImportFromEPSG(4326)
offr=min(r for r,c in w)-1;offc=min(c for r,c in w)-1
h=max(r for r,c in w)-offr+2;k=max(c for r,c in w)-offc+2
d=gdal.GetDriverByName("MEM").Create("",k,h,1,gdal.GDT_Float32)
d.SetProjection(srs.ExportToWkt());d.SetGeoTransform((W+offc*DEG,DEG,0,N-offr*DEG,0,-DEG))
b=d.GetRasterBand(1);b.SetNoDataValue(-9999);b.SetUnitType("mm")
z=np.ones((h,k),dtype=np.float32)*7.25
b.WriteArray(z)
a=score(d,{},m,W,N)
assert a["status"]=="complete" and a["mean_mm"]==7.25
r,c=next(iter(w));z[r-offr,c-offc]=-9999
b.WriteArray(z)
a=score(d,{},m,W,N)
assert a["status"]=="partial_support" and a["mean_mm"] is None and a["valid_area_km2"]<a["support_area_km2"]
# A rectangle spanning both axes must split into four positive pieces.
p=(.049,-.051,.051,-.049)
pieces=weights([p],0,0)
assert len(pieces)==4 and abs(fsum(pieces.values())-rect(*p))<1e-10
# Scale and half-cell registration errors must be rejected, not rounded away.
b.SetScale(2)
try: score(d,{},m,W,N)
except AssertionError: pass
else: raise AssertionError("nonunit scale accepted")
b.SetScale(1)
d.SetGeoTransform((W+(offc+.5)*DEG,DEG,0,N-offr*DEG,0,-DEG))
try: score(d,{},m,W,N)
except AssertionError: pass
else: raise AssertionError("half-cell offset accepted")
print("PASS: support_area; flat field; nodata abstention; off-grid split; scale and grid rejection.")
# A float32 nominal 0.05 degree header is allowed, and both estimates agree on a flat field.
f=float(np.float32(.05))
d.SetGeoTransform((W+offc*DEG,f,0,N-offr*DEG,0,-f))
b.WriteArray(np.full((h,k),7.25,dtype=np.float32))
a=score(d,{},m,W,N)
assert a["status"]=="complete" and a["mean_mm"]==a["stored_affine_mean_mm"]==7.25
print("PASS: float32 nominal-cell metadata accepted; stored-affine check remains exact for flat field.")
