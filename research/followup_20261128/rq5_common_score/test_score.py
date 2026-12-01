"""Exhaustive synthetic cases and command-line boundary checks."""
import copy
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest
from score_dispatch import Case, score
from exact_comparator import exact_comparator

BASE={
    "need":[[2,1],[1,2]], "stock":[3,3], "route":[4,4], "handling":7,
    "cargo":[1,2], "volume":[2,1], "weight":[2,1], "arrival_bp":[[10000,5000],[7500,10000]]
}
def altered(**kw): return BASE|kw
def submit(q): return {"state":"submitted","shipments":q}
def ref(c, flat):
    a,b,x,y=flat
    p,q=c["cargo"]; u,v=c["volume"]
    arrived=[F(n)*F(t,10000) for n,t in zip(flat,sum(c["arrival_bp"],[]))]
    reasons=[]
    if a+b>c["stock"][0] or x+y>c["stock"][1]: reasons+=["stock"]
    if a*p+x*q>c["route"][0] or b*p+y*q>c["route"][1]: reasons+=["route"]
    if (a+b)*u+(x+y)*v>c["handling"]: reasons+=["handling"]
    if any(s>n for s,n in zip(arrived,sum(c["need"],[]))): reasons+=["oversupply"]
    if reasons: return False,[0,1],reasons
    k,m=c["weight"]
    aa,bb,xx,yy=arrived
    (na,nb),(nx,ny)=c["need"]
    lhs=k*na+m*nx; rhs=k*nb+m*ny
    possible=[]
    if lhs: possible.append((k*aa+m*xx)/lhs)
    if rhs: possible.append((k*bb+m*yy)/rhs)
    val=min(possible)
    return True,[val.numerator,val.denominator],[]

class CandidateContract(unittest.TestCase):
    def test_exhaustive(self):
        cases=[
            BASE,
            altered(route=[0,4]),
            altered(need=[[0,1],[0,2]]),
            altered(stock=[0,0]),
            altered(arrival_bp=[[0,10000],[5000,2500]]),
            altered(cargo=[3,1],volume=[1,4],weight=[1,3]),
        ]
        for c in cases:
            check=Case.from_dict(c)
            for a,b,x,y in product(range(4),repeat=4):
                action=submit([[a,b],[x,y]])
                ans=score(check,action)
                self.assertEqual((ans["feasible"],ans["primary"],ans["reasons"]),ref(c,(a,b,x,y)))
        self.assertEqual(len(cases)*4**4,1536)

    def test_semantics(self):
        c=Case.from_dict(BASE)
        cases=[
            (submit([[0,0],[0,0]]),True,[0,1],[]),
            (submit([[1,1],[1,1]]),True,[1,2],[]),
            (submit([[0,0],[0,0],[0,0]]),False,[0,1],["shape"]),
        ]
        # First scenario: 2.75/5 at zone 1 and 2/4 at zone 2, so the min is 1/2.
        for q,f,p,why in cases:
            before=copy.deepcopy(q)
            response=score(c,q)
            self.assertEqual((response["feasible"],response["primary"],response["reasons"]),(f,p,why))
            self.assertEqual(q,before)
        for v in (True,1.0,"1",-1,float("nan"),float("inf")):
            self.assertEqual(score(c,submit([[v,0],[0,0]]))["reasons"],["quantity"])
        for s in ("missing","timed_out","withdrawn"):
            self.assertEqual(score(c,{"state":s}),dict(status=s,feasible=None,primary=None,reasons=[],weighted_delivered=None))
            with self.assertRaises(ValueError):
                score(c,{"state":s,"shipments":[[0,0],[0,0]]})

    def test_case_validation(self):
        for k,v in (("need",[[0,0],[0,0]]),("stock",[False,1]),("handling",-1),
                    ("weight",[1,0]),("cargo",[1,0]),("route",[2.5,4]),
                    ("arrival_bp",[[10001,10000],[10000,10000]])):
            with self.assertRaises(ValueError):
                Case.from_dict(BASE|{k:v})

    def test_comparator(self):
        for raw in (BASE, altered(route=[0,4]), altered(need=[[0,1],[0,2]]),
                    altered(stock=[0,0]), altered(arrival_bp=[[0,10000],[5000,2500]]),
                    altered(cargo=[3,1],volume=[1,4],weight=[1,3])):
            ranks=[]
            for q in product(range(4),repeat=4):
                feasible,ratio,_=ref(raw,q)
                if feasible:
                    delivered=sum(F(n*t*w,10000) for n,t,w in zip(q,sum(raw["arrival_bp"],[]),[raw["weight"][0]]*2+[raw["weight"][1]]*2))
                    ranks.append((-F(*ratio),-delivered,sum(q),q))
            expected=min(ranks)
            c=Case.from_dict(raw)
            report=exact_comparator(c)
            q=tuple(sum(report["submission"]["shipments"],[]))
            self.assertEqual((-F(*report["score"]["primary"]),-F(*report["score"]["weighted_delivered"]),sum(q),q),expected)
            self.assertEqual(report["feasible"],len(ranks))
            self.assertEqual(score(c,report["submission"]),report["score"])
            self.assertEqual(report,exact_comparator(c))
        closure=exact_comparator(Case.from_dict(altered(route=[0,4])))
        self.assertEqual(closure["score"]["primary"],[0,1])
        self.assertGreater(F(*closure["score"]["weighted_delivered"]),0)
        tied=Case.from_dict(dict(need=[[1],[1]],stock=[1,1],route=[1],handling=1,
                                 cargo=[1,1],volume=[1,1],weight=[1,1],arrival_bp=[[10000],[10000]]))
        self.assertEqual(exact_comparator(tied)["submission"]["shipments"],[[0],[1]])
        with self.assertRaisesRegex(ValueError,"limit exceeded"):
            exact_comparator(Case.from_dict(BASE),limit=1)

    def test_cli(self):
        script=Path(__file__).with_name("score_dispatch.py")
        def run(raw):
            return subprocess.run([sys.executable,"-I",str(script)],input=raw,text=True,capture_output=True)
        obj=json.dumps(dict(case=BASE,submission=submit([[1,1],[1,1]])))
        ok=run(obj)
        self.assertEqual(ok.returncode,0,ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["primary"],[1,2])
        for raw in (obj.replace('"handling": 7','"handling": NaN'),
                    obj.replace('"handling": 7','"handling": 7, "handling": 8'),
                    obj.replace('"submitted"','"withdrawn"')):
            failed=run(raw)
            self.assertEqual(failed.returncode,2)
            self.assertEqual(failed.stdout,"")

if __name__=="__main__":
    unittest.main()
