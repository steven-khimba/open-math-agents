"""Exact Laurent restrictions with rational multipliers, coincident slopes and zero rates."""
from itertools import product
from sympy import Poly,QQ,symbols, Rational
t=symbols('t')
def node(j,children=()):
    return j,children
def restrict(tree,rates):
    j,children=tree
    x=Rational(17+2*j,3+j)*t**rates[j]
    for child in children:
        x*=restrict(child,rates)
    assert x.subs(t,1)>1
    return (x-1).expand()
counts=[0,0,0]
for k in range(1,6):
    chain=node(k-1)
    for i in reversed(range(k-1)):
        chain=node(i,[chain])
    forest=[chain,node(0,[node(i) for i in range(1,k)])]
    if k==5:
        forest.append(node(0,[node(1,[node(3)]),node(2,[node(4)])]))
    for tree in forest:
        for rates in product((-1,0,1),repeat=k):
            if not any(rates): continue
            p=Poly((t**k*restrict(tree,rates)).expand(),t,domain=QQ)
            g=p.gcd(p.diff())
            h=p.exquo(g)
            simple=h.exquo(h.gcd(g))
            assert simple.count_roots(0,1)+simple.count_roots(1,None)>int(simple.eval(0)==0)
            counts[0]+=1
            counts[1]+=int(0 in rates)
            counts[2]+=int(min(rates)<0<max(rates))
print(dict(restrictions=counts[0],zero_slopes=counts[1],mixed_signs=counts[2]))
