"""Deterministic fictional grid, see PROTOCOL.md. No input files."""
import csv
from itertools import product
from sys import stdout

def bump(t, c, w):
    return max(0, 1 - abs(t-c)/w)

def upstream(t):
    return 50 + 100*bump(t, 24, 10)

def downstream(t, lag, shift, amp):
    main = sum(w*(upstream(t-lag-i)-50) for i,w in enumerate((.25,.5,.25)))
    return 75 + 1.2*main + amp*bump(t,24+lag+1+shift,6)

def rows():
    for lag,shift,amp,delay,h in product((1,3,6),(-6,0,6),(0,50,100),(0,1,3),(1,3,6)):
        down = lambda t: downstream(t,lag,shift,amp)
        assert abs(sum(down(t)-75 for t in range(65))-(1200+6*amp)) < 1e-9
        errors = [0.]*5
        for t in range(8,49):
            n=t-delay
            d0=down(n)
            du=upstream(n)-upstream(n-h)
            preds = (d0, d0+d0-down(n-h), *(d0+s*du for s in (1,1.2,1.44)))
            assert n <= t < t+h and down(t+h)>=75
            for i,p in enumerate(preds):
                errors[i] += abs(max(0,p)-down(t+h))
        yield (lag,shift,amp,delay,h,41,*(f'{e/41:.9f}' for e in errors))

if __name__ == '__main__':
    w=csv.writer(stdout,lineterminator='\n')
    w.writerow('lag,shift,amp,delay,h,n,persist,own,scale1,scale1_2,scale1_44'.split(','))
    w.writerows(rows())
