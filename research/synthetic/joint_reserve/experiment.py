from csv import writer
from fractions import Fraction as F
from pathlib import Path

STATES = ((0,0),(4,0),(0,4),(4,4))
PLANS = [(a,b,4-a-b) for a in range(5) for b in range(5-a)]
def losses(a,b,c):
    unmet = [(max(0,x-a),max(0,y-b)) for x,y in STATES]
    return tuple(max(0,u+v-max(0,c-1)) for u,v in unmet)
def run(out):
    out.mkdir(parents=True,exist_ok=True)
    plans = {p:losses(*p) for p in PLANS}
    values = {}
    with (out/'policies.csv').open('w',newline='') as f:
        w = writer(f,lineterminator='\n')
        w.writerow(('joint','local_a','local_b','depot','quiet','a_only','b_only','both',
                    'expected_unserved','prob_unserved_ge_5','regret'))
        for k in range(21):
            counts = (k,20-k,20-k,k)
            m = {p:F(sum(z*n for z,n in zip(L,counts)),40) for p,L in plans.items()}
            values[k] = m
            for p,L in plans.items():
                tail = F(sum(n for z,n in zip(L,counts) if z>=5),40)
                w.writerow((F(k,40),*p,*L,m[p],tail,m[p]-min(m.values())))
    with (out/'selection.csv').open('w',newline='') as f:
        w = writer(f,lineterminator='\n')
        w.writerow(('rule','joint','local_a','local_b','depot','score'))
        for k,m in values.items():
            w.writerows(('expected',F(k,40),*p,v) for p,v in m.items() if v==min(m.values()))
        for rule in ('minimax_loss','minimax_regret'):
            scores = {p:max(m[p] - (min(m.values()) if rule=='minimax_regret' else 0)
                            for m in values.values()) for p in PLANS}
            w.writerows((rule,'all',*p,v) for p,v in scores.items() if v==min(scores.values()))
if __name__ == '__main__':
    import sys
    run(Path(sys.argv[1]))
