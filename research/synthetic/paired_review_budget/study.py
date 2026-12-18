"""Synthetic fixed-roster review screening. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
import json

A=(1,4,5,2,6,3,7,8,9,10)
B=(1,2,6,3,7,4,5,8,9,10)
POS={1,3}
NEG={2,8}
UNRESOLVED=sorted(set(A)-POS-NEG)
assert set(A)==set(B) and len(set(A))==len(A)==len(B)
assert not POS & NEG

def closed(a,b,l,h):
    # At fixed unknown-positive count m, lowest/highest possible sum
    # uses the m smallest/largest signed queue-membership weights.
    w=sorted(int(x in a)-int(x in b) for x in UNRESOLVED)
    d=len(a & POS)-len(b & POS)
    intervals=[]
    for m in range(l,h+1):
        lo=d+sum(w[:m])
        hi=d+sum(w[len(w)-m:])
        intervals.append((lo,hi,Fraction(lo,len(POS)+m),Fraction(hi,len(POS)+m)))
    return min(r[0] for r in intervals),max(r[1] for r in intervals),min(r[2] for r in intervals),max(r[3] for r in intervals)

def exhaustive(k,l,h):
    # Independent reference: generate all complete binary outcomes,
    # score both full queues on that same outcome vector, compare.
    rows=[]
    for bits in product((0,1), repeat=len(UNRESOLVED)):
        if not l<=sum(bits)<=h:
            continue
        labels=dict(zip(UNRESOLVED,bits)) | dict.fromkeys(POS,1) | dict.fromkeys(NEG,0)
        p=sum(labels.values())
        a=sum(labels[x] for x in A[:k])
        b=sum(labels[x] for x in B[:k])
        rows.append((a,b,Fraction(a,p),Fraction(b,p)))
    delta=[a-b for a,b,_,_ in rows]
    recall=[a-b for _,_,a,b in rows]
    separate=[min(r[0] for r in rows)-max(r[1] for r in rows),
              max(r[0] for r in rows)-min(r[1] for r in rows)]
    return (min(delta),max(delta),min(recall),max(recall)), separate, len(rows)

out=[]
n=len(UNRESOLVED)
for l,h in combinations(range(n+2),2):
    h-=1
    for k in range(1,len(A)+1):
        ref,sep,count=exhaustive(k,l,h)
        calc=closed(set(A[:k]),set(B[:k]),l,h)
        assert ref==calc
        assert sep[0]<=calc[0]<=calc[1]<=sep[1]
        out.append(dict(lower=l,upper=h,k=k,hits=list(calc[:2]),
                        precision=[str(Fraction(x,k)) for x in calc[:2]],
                        recall=list(map(str,calc[2:])),separate_hits=sep,completions=count))
assert len(out)==280
print(json.dumps({"queue_a":A,"queue_b":B,"positive":sorted(POS),"negative":sorted(NEG),
                  "unresolved":UNRESOLVED,"checks":len(out),"results":out},separators=(",",":")))
