from fractions import Fraction as F
from itertools import product
from pathlib import Path

policies = tuple(product(range(5), repeat=3))
js = tuple(range(10, 21))
weights = (F(1, 4), F(1, 2), F(1))
rows = ['weight\tj_over_40\tpolicy\tminimum_coverage\tuseful_crates\tutility\tregret']
summary = ['weight\trule\tpolicy\tties\tmin_utility\tnominal_utility\tmax_regret\tmin_missing_utility']

def law(policy, j):
    cells = (j-10, 30-j, 20-j, j)
    assert sum(cells) == 40 and sum(cells[2:]) == 20 and cells[1]+cells[3] == 30
    c = v = c_m = v_m = F(0)
    for seen, opened, n_i in product(range(2), repeat=3):
        n = 3+2*n_i
        b = policy[1+n_i] if seen else policy[0]
        a = min(3, 4-b)
        served = min(b, n)*opened
        assert a+b <= 4
        mass = F(cells[2*seen+opened], 80)
        coverage = min(F(a, 3), F(served, n))
        crates = a+served
        c += mass*coverage
        v += mass*crates
        if not seen:
            c_m += 2*mass*coverage
            v_m += 2*mass*crates
    return c, v, c_m, v_m

def label(p):
    return ''.join(map(str,p))

for w in weights:
    outcomes = {(p,j): law(p,j) for p in policies for j in js}
    U = {k:c+w*v for k,(c,v,_,_) in outcomes.items()}
    M = {k:c+w*v for k,(_,_,c,v) in outcomes.items()}
    best = {j:max(U[p,j] for p in policies) for j in js}
    worst = {p:min(U[p,j] for j in js) for p in policies}
    regret = {p:max(best[j]-U[p,j] for j in js) for p in policies}
    def winners(score):
        val = max(map(score, policies))
        chosen = [p for p in policies if score(p) == val]
        return chosen[0], len(chosen)
    nominal,t1 = winners(lambda p:U[p,15])
    robust,t2 = winners(worst.__getitem__)
    reg,t3 = winners(lambda p:-regret[p])
    vis = nominal[1:]
    subgroup = max(range(5), key=lambda b:min(M[(b,*vis),j] for j in js))
    for rule,p,ties in (('nominal',nominal,t1),('maximin',robust,t2),('minimax_regret',reg,t3),
                        ('subgroup', (subgroup,*vis),'-'), ('overflow',(1,*vis),'-')):
        summary.append('\t'.join(map(str,(w,rule,label(p),ties,worst[p],U[p,15],regret[p],min(M[p,j] for j in js)))))
    for j in js:
        for p in policies:
            c,v,*_ = outcomes[p,j]
            assert worst[p]==min(U[p,10],U[p,20])
            assert regret[p]==max(best[e]-U[p,e] for e in (10,20))
            assert U[p,j]*10==(20-j)*U[p,10]+(j-10)*U[p,20]
            rows.append('\t'.join(map(str,(w,j,label(p),c,v,U[p,j],best[j]-U[p,j]))))
Path('POLICIES.tsv').write_text('\n'.join(rows)+'\n',encoding='ascii')
Path('SUMMARY.tsv').write_text('\n'.join(summary)+'\n',encoding='ascii')
