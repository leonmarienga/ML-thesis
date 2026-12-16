import itertools as it
import json

S={'human':[6,7,7],'ai':[8,4,6],'hybrid':[9,9,8]}
B=(4,6,8,10,12)
P=('human','ai','wait1','wait4')
rows=[]
def replay(order, delays, budget, policy):
    total=finished=improved=0
    for i in order:
        if policy in ('human','ai'):
            needed=2 if policy=='human' else 1
            if budget<needed: break
            budget-=needed
            total+=S[policy][i]
        else:
            if budget<2: break
            budget-=2
            cap=int(policy[-1])
            needed=delays[i]+1
            if delays[i]<=cap and budget>=needed:
                budget-=needed
                total+=S['hybrid'][i]
                improved+=1
            else:
                budget-=min(budget,cap,needed)
                total+=S['human'][i]
        finished+=1
    return total,finished,improved
for order in it.permutations(range(3)):
    for d in it.product((1,4),repeat=3):
        for b in B:
            rows.append([*order,*d,b,*it.chain.from_iterable(replay(order,d,b,p) for p in P)])
result={}
for b in B:
    z=[r for r in rows if r[6]==b]
    result[b]={}
    for j,p in enumerate(P):
        at=7+3*j
        result[b][p]=dict(total=sum(r[at] for r in z),finals=sum(r[at+1] for r in z),
                          assisted=sum(r[at+2] for r in z),
                          vs_human=[sum(((r[at]>r[7])-(r[at]<r[7]))==sign for r in z) for sign in (-1,0,1)])
print(json.dumps(dict(rows=len(rows),budget_results=result),sort_keys=True))
