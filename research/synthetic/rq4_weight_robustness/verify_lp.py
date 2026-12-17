import csv
import hashlib
import warnings
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, OptimizeWarning
warnings.filterwarnings('ignore', category=OptimizeWarning)
p=Path(__file__).parent
raw=(p/'cases.csv').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='be431e32ee76a430a4a9d3ae6bc219bbe4b60f7103f753222c2d7c49a5d6e114'
data=defaultdict(dict)
for r in csv.DictReader(raw.decode().splitlines()):
    name=(r['phase'],r['family'],r['regime'],r['case'])
    data[r['shock_fraction'],r['policy']][name]=r
n_checked=0
roots={}
for r in csv.DictReader((p/'RESULTS.csv').open()):
    a=data[r['shock'],r['winner_uniform']]
    b=data[r['shock'],r['runner_up_uniform']]
    assert set(a)==set(b)
    keys=sorted(a)
    n=len(keys)
    d=np.array([float(a[k][r['metric']])-float(b[k][r['metric']]) for k in keys])
    if int(r['fixed_regime_mass']):
        A=np.array([[k[2]==g for k in keys] for g in sorted({k[2] for k in keys})],float)
    else:
        A=np.ones((1,n))
    masses=A.sum(axis=1)/n
    c=float(r['cap_factor'])
    for sign,col in ((1,'min_gap_pp'),(-1,'max_gap_pp')):
        res=linprog(sign*d,A_eq=A,b_eq=masses,bounds=(0,c/n),options={'threads':1})
        assert res.success and abs(100*sign*res.fun-float(r[col]))<5.1e-9,(res.message,r)
        n_checked+=1
    if c!=1:continue
    # Joint LP minimizes c with row n*w_i-c<=0 and mean gap<=0.
    m=np.vstack((np.c_[n*np.eye(n),-np.ones(n)],np.r_[d,0]))
    q=linprog(np.r_[np.zeros(n),1],A_ub=m,b_ub=np.zeros(n+1),
             A_eq=np.c_[A,np.zeros(len(A))],b_eq=masses,bounds=[(0,1)]*n+[(1,48)],
             options={'threads':1})
    root=r['break_even_factor']
    if root=='none': assert q.status==2
    else: assert q.success and abs(q.fun-float(root))<6e-9,(q.message,r)
    roots[(r['shock'],r['metric'],r['fixed_regime_mass'])]=root
assert n_checked==144 and len(roots)==12
print('Verified 144 extrema and 12 break-even feasibility/minimum-cap problems.')
