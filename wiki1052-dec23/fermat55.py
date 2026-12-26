from odd55 import *
def run_seed(seeds,lift=None):
    states = maximum = 0

    def visit(exponents, used, num, den, budget, pending, lower):
        nonlocal states, maximum
        states += 1
        assert 0 < num < den and budget >= 1
        if pending:
            p = max(pending)
            assert p >= lower and p not in exponents
            choices = (p,)
            first = pending[p]
            rest = pending.copy()
            del rest[p]
        else:
            upper = den * (budget.bit_length()+2) // (den-num)
            maximum = max(maximum, upper)
            if upper < lower:
                return
            choices = free_candidates(exponents, used, budget, lower, upper)
            first = 1
            rest = {}

        for p in choices:
            if p in exponents:
                continue
            cutoff = lower if pending else p+1
            e = first
            x = p**e
            while h(x) <= budget:
                if num*(x+1) < den*x:
                    selected = exponents | {p: e}
                    remaining = budget // h(x)
                    new = rest.copy()
                    counts = used.copy()
                    for q, t in certified(h(x)).items():
                        counts[q] = counts.get(q, 0)+t
                        if q in selected:
                            if counts[q] > selected[q]:
                                break
                        elif q < cutoff:
                            break
                        else:
                            new[q] = counts[q]
                    else:
                        minimum = prod(h(q**t) for q, t in new.items())
                        if minimum <= remaining:
                            visit(selected, counts, num*(x+1), den*x,
                                  remaining, new, cutoff)
                e += 1
                x *= p

    def init(pos,exps,used,num,den,budget):
        if pos==len(seeds):
            pending={q:t for q,t in used.items() if q not in exps}
            if all(used[p]<=e for p,e in exps.items()) and prod(h(q**t) for q,t in pending.items())<=budget:
                visit(exps,used,num,den,budget,pending,3)
            return
        p=seeds[pos]
        e=1+int(p==lift)
        base=p**e
        x=base
        while x//base<=budget:
            payments=used.copy()
            for q,t in certified(h(x)).items():
                if q<2**39:
                    payments[q]=payments.get(q,0)+t
            init(pos+1,exps|{p:e},payments,num*(x+1),den*x,budget//(x//base))
            e+=1
            x*=p
    init(0,{},{q:1+int(q==lift) for q in seeds},1,2,BUDGET)
    return states, maximum

if __name__=="__main__":
    from pathlib import Path
    data={i:[2**(2**i)+1] for i in range(1,5)}
    for seeds in data.values():
        assert certified(seeds[0])=={seeds[0]:1}
    for line in Path('small55.log').read_text().splitlines():
        v,p=map(int,line.split())
        if certified(p)=={p:1}:
            assert p<2**38 and pow(2,2**v,p)==p-1
            assert pow(2,2**v,p*p)!=p*p-1
            data.setdefault(v,[]).append(p)
    for v,seeds in sorted(data.items(),reverse=True):
        result=run_seed(seeds)
        print(v,seeds,result,flush=True)
        assert 110*(1+result[1])<2**39
