from fractions import Fraction as F
from itertools import product, combinations
import hashlib
import json
from pathlib import Path
import sys

N = (F(3,5),F(1,5))
A = (F(2,5),F(1,10))
O = (F(1,2),F(3,10))
E = F(1,4)
TH = 14

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def design(rates):
    return [(k*(1-k)**t,l*(1-l)**t,F(0)) for t in range(7) for k,l in [rates]]

def constraints(p, readings, rates, bias):
    d = design(rates)
    f = tuple(map(sum, zip(*d[3:7])))
    rows = [(F(-1),0,0),(0,F(-1),0),(1,1,0),(-1,-1,0),(0,0,1),(0,0,-1)]
    rhs = [0,0,p*F(23,20),-p*F(17,20),bias,bias]
    for (a,b,_),z in zip(d,readings):
        rows.extend([(a,b,1),(-a,-b,-1)])
        rhs.extend([z+E,-z+E])
    return f,rows,rhs

def solve(rows,rhs):
    mat = [[F(x) for x in (*r,b)] for r,b in zip(rows,rhs,strict=True)]
    for j in range(3):
        pivot = next((i for i in range(j,3) if mat[i][j]),None)
        if pivot is None:
            return
        mat[pivot],mat[j] = mat[j],mat[pivot]
        s = mat[j][j]
        mat[j] = [v/s for v in mat[j]]
        for i in range(3):
            if i != j:
                s = mat[i][j]
                if s:
                    mat[i] = [v-s*w for v,w in zip(mat[i],mat[j],strict=True)]
    return tuple(r[-1] for r in mat)

def exact(f,rows,rhs):
    vals = []
    for idx in combinations(range(len(rows)),3):
        q = solve([rows[i] for i in idx],[rhs[i] for i in idx])
        if q is not None and all(dot(row,q)<=b for row,b in zip(rows,rhs,strict=True)):
            vals.append(dot(f,q))
    return None if not vals else (min(vals),max(vals))

def lp_check(f,rows,rhs,res):
    from scipy.optimize import linprog
    for sign,index in [(1,0),(-1,1)]:
        lp = linprog([sign*float(x) for x in f],A_ub=rows,b_ub=rhs,
                     bounds=[(None,None)]*3,method='highs')
        if res is None:
            assert lp.status == 2, lp.message
        else:
            assert lp.success and abs(sign*lp.fun-float(res[index])) <= 1e-7, lp.message

def main(check):
    assert hashlib.sha256(Path('PROTOCOL.md').read_bytes()).hexdigest()=='7e90b585fe77997e82c353f15221837084c4f4ec619a28ba5308ddab46e7a9c4'
    output = {}
    ledger = {}
    checks = 0
    for label,rates,b in [('nominal',N,0),('bias',N,1),('alternative',A,1),('unlisted_rates',O,1),('excess_bias',A,F(5,2))]:
        data = []
        for p,h,n in product(range(20,51,10),(F(1,10),F(1,2),F(9,10)),(-E,F(0),E)):
            # Independently generate flows by advancing storage, not impulse coefficients.
            x,y = p*h,p*(1-h)
            flow = []
            for _ in range(7):
                u,v = x*rates[0],y*rates[1]
                x,y = x-u,y-v
                flow.append(u+v)
            assert sum(flow)+x+y == p
            actual = sum(flow[3:7])
            obs = [flow[t]+b+(-1)**t*n for t in range(3)]
            cases = {}
            for key,rs,nn,bb in [('fixed2',[N],2,0),('bias2',[N],2,1),('profile2',[N,A],2,1),('profile3',[N,A],3,1)]:
                pieces = []
                for r in rs:
                    f,rows,rhs=constraints(p,obs[:nn],r,bb)
                    ans = exact(f,rows,rhs)
                    if check:
                        lp_check(f,rows,rhs,ans)
                        checks += 2
                    if ans is not None:
                        pieces.append(ans)
                if pieces:
                    lo,hi=min(a for a,_ in pieces),max(b for _,b in pieces)
                    call='positive' if lo>=TH else ('negative' if hi<TH else 'abstain')
                    result=(True,lo<=actual<=hi,any(a<=actual<=b for a,b in pieces),hi-lo,call)
                else:
                    result=(False,False,False,None,'abstain')
                cases[key]=(result,pieces)
            data.append((actual,cases))
            ledger[f'{label}:{p}:{h}:{n}']={'actual':str(actual),'readings':list(map(str,obs)),'models':{
                key:{'pieces':[[str(a),str(b)] for a,b in intervals],'call':result[-1]}
                for key,(result,intervals) in cases.items()}}
        common=[(a,c) for a,c in data if c['profile2'][0][0] and c['profile3'][0][0]]
        def width(rows):
            return round(float(sum(rows)/len(rows)),6) if rows else None
        output[label]={'common_profile_n':len(common)}
        for key in cases:
            rows=[(a,c[key][0]) for a,c in data]
            output[label][key]={'feasible':sum(z[0] for _,z in rows),'hull_cover':sum(z[1] for _,z in rows),
                'union_cover':sum(z[2] for _,z in rows),'mean_width':width([z[3] for _,z in rows if z[0]]),
                'common_profile_width':width([c[key][0][3] for _,c in common]) if key.startswith('profile') else None,
                'calls':sum(z[4]!='abstain' for _,z in rows),
                'wrong':sum((z[4]=='positive' and a<TH) or (z[4]=='negative' and a>=TH) for a,z in rows)}
    print(json.dumps({'summary':output,'ledger':ledger},indent=2,sort_keys=True))
    if check:
        print(f'{checks} HiGHS min/max or infeasibility checks passed.',file=sys.stderr)

if __name__=='__main__':
    main('--check' in sys.argv)
