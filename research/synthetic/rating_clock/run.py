import csv,sys
from fractions import Fraction as F
from itertools import product
w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(["width","step","alpha","noise","n","static","backward","centered"])
for L,dt,a,e in product((3,6),(1,2),(F(0),F(1,2)),(F(0),F(1,2))):
    def h(t):
        x=F(t,L)
        return 2+8*(1-x*x)**2 if abs(x)<=1 else F(2)
    def slope(t):
        x=F(t,L)
        return -32*x*(1-x*x)/L if abs(x)<=1 else F(0)
    def obs(i):
        return h(i*dt) + (e if i%2==0 else -e)
    times=range(-(L//dt),L//dt+1)
    err=[F(0)]*3
    for i in times:
        q=h(i*dt)+a*slope(i*dt)
        s=obs(i)
        estimates=(s,s+(s-obs(i-1))/(2*dt),s+(obs(i+1)-obs(i-1))/(4*dt))
        for k,p in enumerate(estimates):
            err[k]+=abs(p-q)
    w.writerow([L,dt,a,e,len(times),*(v/len(times) for v in err)])
