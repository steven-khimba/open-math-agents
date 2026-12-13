"""Check the tree calculation against direct modular tests and small square differences."""
from directed_tree import *
from math import gcd
from functools import lru_cache
from parity_columns import factors,odd
@lru_cache(None)
def squares(p):return {x*x%p for x in range(1,p)}
def subs(S):
    for i in range(len(S)+1):yield from combinations(S,i)
def direct(a,P,H):
    O=[a]+P
    D=prod(O)
    for J in subs(H):
        if not J:continue
        for k in (3,4):
            E=2**k*D
            X=prod(q for q in J if -E%q in squares(q))
            Y=prod(J)//X
            for I in subs(O):
                m=prod(I);n=E//m
                if X%8!=(m+n)%8 or Y%8!=(m-n)%8:continue
                if any(X*(m+n)%p not in squares(p) or Y*(m-n)%p not in squares(p) for p in O):continue
                if any((Y if X%q==0 else X)*2*m%q not in squares(q) for q in J):continue
                yield J
                break
            else:continue
            break
def compare(a,P,H):
    one=set(survivors(a,P,H));two=set(direct(a,P,H))
    assert one==two,(a,P,H,one,two)
    return len(one)
more=[(3,[17],[11,43,107,163,491]),(3,[17,73],[59,19,139,107,547]),
      (3,[17,73,409],[11,43,139,59,131,499])]
for a,P,H in examples+more:
    assert not compare(a,P,H)
    print('excluded',a,P,H)
total=live=0
for P in [[],[17],[17,73],[17,73,409]]:
    for H in combinations([q for q in range(11,150,8) if prime(q)],4):
        total+=1
        live+=bool(compare(3,P,list(H)))
print('compared',total,'nonempty',live)
tested=0
for X in range(3,1200,2):
    for Y in range(1,X,2):
        E=X*X-Y*Y
        if E%16 or gcd(X,Y)>1:continue
        O=odd(E)
        if sum(p%8==3 for p in O)!=1 or any(p%8 not in (1,3) for p in O):continue
        a=next(p for p in O if p%8==3)
        P=sorted(set(O)-{a})
        H=sorted(odd(X*Y)+[p for p,v in factors(E) if p!=2 and v%4==2])
        if not all(q%8==3 for q in H) or graph(a,P,H) is None:continue
        assert tuple(odd(X*Y)) in set(survivors(a,P,H)),(X,Y,a,P,H)
        tested+=1
print('genuine square differences',tested)
