"""Exact superpopulation stress test for two crossed sampling units."""
from collections import Counter
from fractions import Fraction as F
from math import comb
import csv
import sys

N=(8,16,32,64)


def rows():
    for n in N:
        for m in sorted({1,2,4,8,n}):
            for world,amplitude in [('heterogeneous',9),('homogeneous',0)]:
                d=Counter()
                den=2**(m+n)
                for h in range(m+1):
                    for j in range(n+1):
                        units=amplitude*(2*h-m)*(n//m)+4*(2*j-n)
                        d[units]+=comb(m,h)*comb(n,j)
                assert sum(d.values())==den and sum(k*v for k,v in d.items())==0
                var=F(sum(k*k*v for k,v in d.items()),den*n*n)
                assert var==F(amplitude**2,m)+F(16,n)
                sign=F(sum(v for k,v in d.items() if k<=-3*n),den)
                radius=min(F(k,n) for k in sorted(set(abs(x) for x in d))
                           if 20*sum(v for x,v in d.items() if abs(x)<=k)>=19*den)
                actual=F(sum(v for k,v in d.items() if abs(F(k,n))<=radius),den)
                yield n,m,world,len(d),3,var,sign,radius,actual


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(('pairs','scenarios','world','support','mean','variance','p_nonpositive','radius95','p_within_radius'))
    out.writerows(rows())
