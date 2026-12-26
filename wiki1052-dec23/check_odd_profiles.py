"""Finite exact checks for profile separation and terminal localisation."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
from sympy import divisors, factorint
from pathlib import Path

stats=Counter()
def terminal_test(p,H,gamma,delta,N,ratio,V,par,X,h,edge):
    J,M,r=check(p,H,gamma,delta,N,ratio,V,par,X,h,edge)
    A=prod((F(X[v]+1,X[v]) for v in V),start=F(1))
    R=F(M*delta,J*gamma)*F(p)**(r-N)
    assert R==ratio*A
    if not V:
        assert A==1
        return J,M,r
    assert R!=1
    v=min(V,key=lambda v:X[v])
    k=0
    while True:
        children=[w for w in V if par[w]==v]
        if not children:break
        v=children[0]
        k+=1
    assert 1<=(A-1)*X[v]<=2*J*len(V)
    assert M%((X[v]+1)//p**h[v])==0
    stats2['nonempty']+=1
    stats2['walks']+=k>0
    stats2['shared']+=J>1
    return J,M,r
stats2=Counter()
# Reuse the pre-existing complete and partial forest cases.
source=Path(__file__).with_name('check_odd_layer_cost.py').read_text()
import ast
tree=ast.parse(source)
for node in ast.walk(tree):
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='check':
        node.func.id='terminal_test'
exec(compile(tree,'check_odd_layer_cost.py','exec'))
print('terminals',dict(stats2))
assert stats2['walks']>0
stats.clear()
for p in (2,3,5,11):
    for g in (1,2,3):
        data={}
        for d in divisors(3*5*7*11*13):
            s=set(factorint(d))
            data[d]=s,prod((1+F(1,p**(g*t)))**((-1)**len(factorint(d//t))) for t in divisors(d))
        for (s,x),(t,y) in combinations(data.values(),2):
            if (len(s)-len(t))%2:continue
            ell=min(s^t)
            z=abs(x-y)*p**(g*ell)
            assert F(1,4)<z<4
            stats['binary' if p==2 else 'odd']+=1
print(dict(stats))
