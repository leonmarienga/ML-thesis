"""Different meanings of precipitation and discharge breakpoints; fictional values."""
from fractions import Fraction as F
import json

def resample(points,edges,rain):
    if len(points)<2 or any(b[0]<=a[0] or v<0 for a,b in zip(points,points[1:]) for _,v in (a,b)):
        raise ValueError('invalid breakpoints')
    if len(edges)<2 or any(b<=a for a,b in zip(edges,edges[1:])):
        raise ValueError('invalid edges')
    if edges[0]<points[0][0] or edges[-1]>points[-1][0]:
        raise ValueError('unbracketed interval')
    if rain and any(b[1]<a[1] for a,b in zip(points,points[1:])):
        raise ValueError('unresolved counter reset')
    results=[]
    for lo,hi in zip(edges,edges[1:]):
        val=F(0)
        for (t,x),(u,y) in zip(points,points[1:]):
            a,b=max(lo,t),min(hi,u)
            if a>=b:
                continue
            slope=F(y-x,u-t)
            if rain:
                val+=(b-a)*slope
            else:
                val+=(2*x+slope*(a+b-2*t))*(b-a)*F(60,2) # minutes -> seconds
        results.append(val)
    return results

def main():
    T=[0,15,30,45,60]
    P=[(0,0),(12,4),(42,10),(60,10)]
    Q=[(0,2),(20,8),(60,4)]
    p=resample(P,T,True)
    q=resample(Q,T,False)
    assert p==[F(23,5),3,F(12,5),0] and sum(p)==10
    assert sum(q)==(2+8)*600+(8+4)*1200==20400
    # Cross-check integrating at every native integer-minute midpoint.
    def midpoint(points,i):
        t=F(2*i+1,2)
        return next(x+F(y-x,u-s)*(t-s) for (s,x),(u,y) in zip(points,points[1:]) if s<=t<=u)
    assert q==[60*sum(midpoint(Q,i) for i in range(lo,hi)) for lo,hi in zip(T,T[1:])]
    for x,y,r in [(Q,[-1,15],False),([(0,1),(15,0)],T[:2],True),
                  ([(0,1),(0,2)],T[:2],False),(Q,[0,15,15],False)]:
        try:
            resample(x,y,r)
        except ValueError:
            pass
        else:
            raise AssertionError('bad input accepted')
    print(json.dumps({'rain_quarter_mm':[str(x) for x in p],
                      'discharge_quarter_liters':[str(x) for x in q],
                      'discharge_hour_liters':int(sum(q))},indent=2))
if __name__=='__main__': main()
