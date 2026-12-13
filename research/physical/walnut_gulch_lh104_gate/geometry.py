"""Check only geographic support and explicitly typed instrument identities."""
import hashlib
import json
from math import hypot
from pathlib import Path
import sys

SITES = ['wg_rg083','wg_rg183','wg_rg104','wg_rg384','wg_flum104','lh_met',
         'LHJPLTDR1','LHJPLTDR2','LHTrench','SoilScape: Node#1502']

def load(path, expected):
    b=path.read_bytes()
    assert hashlib.sha256(b).hexdigest()==expected
    j=json.loads(b)
    assert j["spatialReference"]["wkid"]==26912
    return j["features"]

def edges(r):
    assert r[0]==r[-1]
    return zip(r,r[1:])

def distance(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    v=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/v)) if v else 0
    return hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)

def within(p,r):
    x,y=p
    return sum(x<a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1])
               for a,b in edges(r) if (a[1]>y)!=(b[1]>y))%2

def area(r):
    x,y=r[0]
    return abs(sum((a[0]-x)*(b[1]-y)-(b[0]-x)*(a[1]-y) for a,b in edges(r)))/2

def main(root):
    pts=load(root/'local.json','68ae7686d557caa33467fba440732033ef2569eab8bcbe3448d12f0cc614564e')
    polygons=load(root/'subwatersheds.json','c829550bd6a293074344e1f9621c0feb12cb9cb781cab5896b7c2cf70432ed11')
    rings={}
    poly=[]
    for rec in sorted(polygons,key=lambda f:f['attributes']['SUBWS_NUM']):
        a=rec['attributes']; n=a['SUBWS_NUM']
        assert len(rec['geometry']['rings'])==1
        r=rec['geometry']['rings'][0];rings[n]=r
        poly.append(dict(id=n,object_id=a['OBJECTID'],layer_area_field=a['Shape__Area'],
                         grid_area_m2=round(area(r),3)))
    subset={}
    for rec in pts:
        a=rec['attributes'];name=a['name'].strip()
        if name not in SITES: continue
        assert name not in subset
        p=rec['geometry']['x'],rec['geometry']['y']
        subset[name]=dict(name=name,type=a['siteTypeStr'],id=a['instrument_ID'],xy=p,
                          digital_years=a['Digital_Years'],catalogued_in_db=a['In_DB'],
                          catalogued_published=a['Published'],area_acres=a['Area_acres'],
                          polygons=[dict(id=n,inside=bool(within(p,r)),boundary_distance_m=round(min(distance(p,x,y) for x,y in edges(r)),3))
                                    for n,r in sorted(rings.items())])
    f=subset['wg_flum104']['xy']
    for a in subset.values():
        a['distance_to_flume104_m']=round(hypot(a['xy'][0]-f[0],a['xy'][1]-f[1]),3)
    assert set(subset)==set(SITES)
    print(json.dumps(dict(crs=26912,polygons=poly,sensors=[subset[n] for n in SITES]),indent=2))

if __name__=='__main__':
    main(Path(sys.argv[1]))
