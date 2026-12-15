from fractions import Fraction
from itertools import permutations
from math import prod
from sympy import factorint
from collections import Counter
import ast,sys
def solve(xs,verbose=False):
    N=1<<len(xs)
    r=[Fraction(1,2)]*N
    d=[1]*N; m=[1]*N; ways=[1]*N
    def bits(s):
        while s:
            yield s&-s
            s-=s&-s
    def row(b):return xs[b.bit_length()-1]
    def order(s,rev,greedy):
        best=1; path=[];t=s if rev else 0
        while t!=(0 if rev else s):
            score=d if greedy else m
            b=min(bits(t if rev else s^t),key=lambda b:(score[t^b],d[t^b],row(b)))
            path.append(row(b));t^=b
            best=max(best,d[t])
        return max(best,d[s]),path[::-1] if rev else path
    stats=Counter()
    for s in range(1,N):
        x=row(s&-s);r[s]=r[s&(s-1)]*Fraction(x+1,x)
        assert r[s]<1
        d[s]=r[s].denominator-r[s].numerator
        m[s]=max(d[s],min(m[s^b] for b in bits(s)))
        for rev in [False,True]:
            g,path=order(s,rev,True)
            assert g>=m[s]
            if g>m[s]:stats['reverse' if rev else 'forward']+=1
        if s.bit_count()<=5 and verbose:
            def cost(perm):
                t=0;z=1
                for b in perm:
                    t|=b;z=max(z,d[t])
                return z
            assert m[s]==min(map(cost,permutations(bits(s))))
    opt=m[-1]
    for s in range(1,N):
        ways[s]=sum(ways[s^b] for b in bits(s)) if d[s]<=opt else 0
    assert ways[-1]>0 and order(N-1,True,False)[0]==opt
    if verbose:
        print('rows',xs,'opt',order(N-1,True,False),'count',ways[-1],'greedy fwd/rev',*[order(N-1,k,True)[0] for k in (False,True)],'subsets',N-1,'misses',dict(stats))
    return opt,order(N-1,True,True)[0],order(N-1,False,True)[0]
for n in (6,60,90,87360,146361946186458562560000):
    xs=sorted(int(p**e) for p,e in factorint(n).items() if p!=2)
    assert prod(x+1 for x in xs)*(n//prod(xs)+1)==2*n
    solve(xs,True)
if len(sys.argv)>1:
    controls=set()
    for line in open(sys.argv[1]):
        n,b,path=ast.literal_eval(line)
        xs=tuple(sorted(list(path)+[int(p**e) for p,e in factorint(n).items() if p!=2]))
        assert prod(x+1 for x in xs)*(2**b+1)==2**(b+1)*prod(xs)
        controls.add(xs)
    outcomes=[(solve(xs),xs) for xs in sorted(controls)]
    print('distinct models',len(outcomes),'largest optimum',max(outcomes))
    for k in (1,2):
        bad=[o for o in outcomes if o[0][k]>o[0][0]]
        print('reverse' if k==1 else 'forward','misses',len(bad),'first',bad[:1])
