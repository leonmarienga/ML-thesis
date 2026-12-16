import itertools, json, hashlib
from collections import Counter
names="ABCDEF"
truth=set("ACE")
rosters={"high":dict(zip(names,[90,95,75,65,40,20])),"drift":dict(zip(names,[80,55,75,65,40,20]))}
rules=["greedy","high","reserve","rank","oracle"]

def select(order,scores,rule):
    if rule=="rank":
        top=set(sorted(order,key=scores.get,reverse=True)[:2])
        return "".join(x for x in order if x in top)
    if rule=="oracle":
        return "".join(x for x in order if x in truth)[:2]
    reviewed=[]
    for j,x in enumerate(order,1):
        if len(reviewed)==2:break
        lower=85 if rule=="high" or (rule=="reserve" and j<=4 and len(reviewed)==1 and scores[reviewed[0]]<85) else 60
        if scores[x]>=lower:reviewed.append(x)
    return "".join(reviewed)

def main():
    result={}
    for label,scores in rosters.items():
        ledger=[]; counts=Counter()
        top=set(select(names,scores,"rank"))
        for order in map("".join,itertools.permutations(names)):
            selected=[select(order,scores,r) for r in rules]
            ledger.append([order,*selected])
            rank=len(set(selected[3])&truth)
            stratum="early" if top<=set(order[:3]) else "late" if top<=set(order[3:]) else "spread"
            for rule,flags in zip(rules,selected):
                n=len(flags); hit=len(set(flags)&truth)
                for key,val in {"orders":1,"reviews":n,"hits":hit,"false":n-hit,"misses":3-hit,
                      f"review{n}":1,f"hit{hit}":1,"wins":int(hit>rank),"ties":int(hit==rank),"losses":int(hit<rank)}.items():
                    for s in ["all",stratum]:counts[rule,s,key]+=val
        result[label]={"ledger_sha256":hashlib.sha256(json.dumps(ledger,separators=(",",":")).encode()).hexdigest(),
                       "summaries":{r:{s:{k:v for (p,g,k),v in counts.items() if (p,g)==(r,s)}
                              for s in ["all","early","late","spread"]} for r in rules}}
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=="__main__":main()
