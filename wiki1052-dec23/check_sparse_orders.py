"""Small exact checks for SparseOrders. Run with assertions enabled."""
from sympy import factorint, n_order, divisors, mobius, totient
from itertools import combinations
from fractions import Fraction
from math import prod, comb
from random import Random
from collections import Counter

def strip(x,S):
    out=[]
    for p in S:
        e=0
        while x%p==0:
            x//=p
            e+=1
        out.append(e)
    return x,tuple(out)

def partitions(s, triple):
    if not s:
        yield []
        return
    if triple:
        for B in combinations(s,3):
            for rest in partitions([i for i in s if i not in B],False):
                yield [B]+rest
    else:
        for j in s[1:]:
            for rest in partitions([i for i in s[1:] if i!=j],False):
                yield [(s[0],j)]+rest

def check_blocks():
    random=Random(1052)
    for n in range(4,12):
        allparts=list(partitions(list(range(n)),n%2))
        uses=Counter(B for P in allparts for B in P)
        b=n//2
        assert all(m*b<=len(allparts) for m in uses.values())
        for size in (2,3):
            prob=Fraction(n%2 if size==3 else b-n%2,comb(n,size))
            assert all(Fraction(uses[B],len(allparts))==prob for B in combinations(range(n),size))
            assert sum(uses[B] for B in combinations(range(n),size))==len(allparts)*(
                (n%2 if size==3 else b-n%2))
        for _ in range(5):
            costs={B:random.randrange(100) for B in uses}
            assert b*min(sum(costs[B] for B in P) for P in allparts)<=sum(costs.values())
        print('prime factors',n,'partitions',len(allparts),'largest inclusion probability',Fraction(max(uses.values()),len(allparts)))

def main():
    seen={}
    groups=Counter()
    for a in range(1,151):
        Y=(1<<a)+1
        facts={int(q):int(e) for q,e in factorint(Y).items()}
        assert prod(q**e for q,e in facts.items())==Y
        for d in divisors(a):
            if (a//d)%2==0:
                continue
            Q={q for q in facts if n_order(2,q)==2*d}
            events=[(d//r,int(mobius(r))) for r in divisors(d) if r%2 and mobius(r)]
            F=prod(Fraction((1<<h)+1)**mu for h,mu in events)
            N=int(totient(2*d))
            assert N==sum(h*mu for h,mu in events)
            original={q:0 for q in Q}
            z=(1<<d)+1
            for q in Q:
                while z%q==0:
                    original[q]+=1
                    z//=q
            u=F/prod(q**e for q,e in original.items())
            assert u.denominator==1 and (u==1 or u==max(factorint(2*d)))
            groups['groups']+=1
            groups['with imprimitive factor']+=int(u>1)
            groups['>=4 events']+=int(len(events)>=4)
            for lifts in (False,True):
                X={q:q**(facts[q]+(1+(q%3)) * lifts) for q in Q}
                V=prod(X.values())*u/F
                assert V.denominator==1
                A=prod(Fraction(x+1,x) for x in X.values())
                R=u*prod(x+1 for x in X.values())/V/(1<<N)
                assert R/A==F/(1<<N)
                k=sum(1 for p in factorint(d) if p!=2)
                cutoff=Fraction(d,4*3**k)
                assert 2**k*cutoff<=Fraction(N,4)
                if 2*len(Q)<Fraction(3*N,4):
                    # Process both signs of the correction, tracking exact dyadic valuation.
                    partial=R
                    for h,mu in sorted(events):
                        if h>=cutoff:
                            break
                        partial*=Fraction((1<<h)+1,1<<h)**(-mu)
                        assert partial.denominator%2==0
                        groups['processed corrections']+=1
                for S in ((2,3),(2,5,7,11)):
                    for q,x in X.items():
                        H,exps=strip(x+1,S)
                        assert exps[0] in (1,2)
                        key=(S,H,exps)
                        assert H*prod(p**e for p,e in zip(S,exps))==x+1
                        assert seen.setdefault(key,d)==d
                        groups['rows checked']+=1
    print(dict(groups),'distinct encodings',len(seen))
    check_blocks()
if __name__=='__main__':
    main()
