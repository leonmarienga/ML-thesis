from collections import deque
from fractions import Fraction as F
from hashlib import sha256
from heapq import heappush,heappop
from io import BytesIO,StringIO
import csv
import json
from pathlib import Path
from zipfile import ZipFile

HASH="388c2789570e5975fe909033e34bedbe5d7bde5e6d7f9b7d7c1eaf04e58bc732"
SUB="04e41e2078bf44f520b948004b0981dc2de1c899d0ca360ac59cc7dad9b9e622"
N=((0,1),(0,-1),(1,0),(-1,0))
def load(path):
    assert sha256(path.read_bytes()).hexdigest()==HASH
    with ZipFile(path) as a:
        assert len(a.namelist())==8 and not any(x.lower().startswith("test8") for x in a.namelist())
        raw=a.read("Test1_dataset_2010.zip")
    assert sha256(raw).hexdigest()==SUB
    with ZipFile(BytesIO(raw)) as b:
        def read(s):
            name,=[x for x in b.namelist() if x.lower().endswith(s.lower())]
            return b.read(name).decode()
        dem=read(".asc").splitlines()
        m={k.lower():int(v) for k,v in (row.split() for row in dem[:6])}
        nx,ny,d=m["ncols"],m["nrows"],m["cellsize"]
        assert m==dict(ncols=371,nrows=71,cellsize=2,xllcorner=-20,yllcorner=-20,nodata_value=-999)
        raster=[row.split() for row in dem[6:]]
        assert len(raster)==ny and all(len(v)==nx for v in raster)
        cols=[i for i in range(nx) if 0<=m["xllcorner"]+(i+.5)*d<700]
        rows=[i for i in range(ny) if 0<=m["yllcorner"]+(ny-i-.5)*d<100]
        grid=[[F(raster[r][c]) for c in cols] for r in reversed(rows)]
        assert len(grid)==50 and len(grid[0])==350 and all(v!=-999 for row in grid for v in row)
        bc=list(csv.reader(StringIO(read("Test1BC.csv"))))[1:]
        knots=[(int(t),F(z)) for t,z in bc]
        assert knots==[(0,F("9.7")),(5,F("9.7")),(60,F("10.35")),(660,F("10.35")),
                       (720,F("9.7")),(1200,F("9.7"))]
        points=[(int(x),int(y)) for _,x,y in list(csv.reader(StringIO(read("Test1output.csv"))))[1:]]
        assert points==[(400,50),(600,50)]
    return grid,points

def neighbours(h,w,r,c):
    for dr,dc in N:
        i,j=r+dr,c+dc
        if 0<=i<h and 0<=j<w: yield i,j

def minimax(g):
    h,w=len(g),len(g[0])
    costs={(r,0):g[r][0] for r in range(h)}
    heap=[]
    for (r,c),val in costs.items(): heappush(heap,(val,r,c))
    while heap:
        level,r,c=heappop(heap)
        if level!=costs[r,c]: continue
        for i,j in neighbours(h,w,r,c):
            need=max(level,g[i][j])
            if (i,j) not in costs or need<costs[i,j]:
                costs[i,j]=need
                heappush(heap,(need,i,j))
    assert len(costs)==h*w
    return costs

def flood_fill(g,z):
    h,w=len(g),len(g[0])
    visited={(r,0) for r in range(h) if g[r][0]<z}
    q=deque(visited)
    while q:
        r,c=q.popleft()
        for i,j in neighbours(h,w,r,c):
            if (i,j) not in visited and g[i][j]<z:
                visited.add((i,j));q.append((i,j))
    return visited

def summary(g,points,step):
    cost=minimax(g)
    rows={}
    point_idx=[(y//step,x//step) for x,y in points]
    for z in map(F,("9.7","10.35")):
        wet={(r,c) for r,rs in enumerate(g) for c,v in enumerate(rs) if v<z}
        v=flood_fill(g,z)
        assert v=={k for k,lv in cost.items() if lv<z} and v<=wet
        rows[str(float(z))]={"sublevel_area_m2":len(wet)*step**2,"connected_area_m2":len(v)*step**2,
                    "sublevel_volume_m3":str(sum(z-g[r][c] for r,c in wet)*step**2),
                    "connected_volume_m3":str(sum(z-g[r][c] for r,c in v)*step**2),
                    "point_connected":[p in v for p in point_idx]}
    return {"shape_south_to_north":[len(g),len(g[0])],
            "sill_required_m":[str(cost[p]) for p in point_idx],"stages":rows}

if __name__=="__main__":
    g,p=load(Path("benchmark.zip"))
    agg=[[sum(g[r+i][c+j] for i in range(5) for j in range(5))/25
          for c in range(0,350,5)] for r in range(0,50,5)]
    print(json.dumps({"native_2m":summary(g,p,2),"mean_10m":summary(agg,p,10),
                      "dynamic_solver_executed":False},sort_keys=True,indent=2))
