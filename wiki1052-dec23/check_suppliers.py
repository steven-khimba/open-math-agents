"""Exact controls for stripping repeated factors in SeedSuppliers.md."""
import ast
from collections import Counter
from itertools import product
from math import gcd,prod
from pathlib import Path
from sympy import Poly, symbols

x=symbols('x')
tree=ast.parse(Path(__file__).with_name('check_height.py').read_text())
known=ast.literal_eval(next(t.value for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='known'))
stats=Counter()

def test(G,A,d,M,Rd,C,p,W):
    # Rd = d*R. C bounds the sum of absolute unscaled coefficients.
    H=Poly(1+2**A*x**d,x,domain='ZZ')
    J=G
    rounds=0
    while True:
        B=J.gcd(H)
        if B.degree()==0:
            break
        J=J.exquo(B)
        rounds+=1
    stats['systems']+=1
    stats['shared']+=int(rounds>0)
    stats['repeated']+=int(rounds>1)
    K=G.exquo(J)
    assert abs(K.eval(0))==1 and K*J==G
    assert (2**A+1)%p==0
    if M:
        assert G.count_roots(0,1)>0 and K.degree()<M
        assert J.count_roots(0,1)>0
    for (j,),v in J.terms():
        v=abs(int(v))
        assert v**d <= C**d*2**(A*j+Rd+2*d*M)
        assert d*((v&-v).bit_length()-1)>=A*j-Rd
    res=abs(int(H.resultant(J)))
    assert res>0
    num,rem=divmod(res*2**Rd,2**(A*J.degree()))
    assert not rem and 0<num<=((M+1)*C)**d*2**(2*Rd+2*d*M)
    if abs(J.eval(1))>W:
        stats['prime_survives']+=1
        assert J.eval(1)%p==0 and num%p==0

for e in known:
    a=e[2]
    X={p:p**v for p,v in e.items()}
    edge={}
    for p,t in X.items():
        y=t+1
        for q in e:
            d=1
            while y%q==0:
                y//=q
                d*=q
            if d>1: edge[p,q]=d
        assert y==1
    todo=[frozenset([(2,r)]) for p,r in edge if p==2]
    seen=set()
    while todo:
        chosen=todo.pop()
        if chosen in seen: continue
        seen.add(chosen)
        vertices={q for p,q in chosen}
        todo.extend(chosen|{(u,v)} for u,v in edge if u in vertices and v!=2 and v not in vertices)
        r=next(q for p,q in chosen if p==2)
        child={u:[q for p,q in chosen if p==u] for u in vertices}
        I={v:prod(edge[p,q] for p,q in edge if q==v and (p,q) not in chosen) for v in vertices}
        O={v:prod(edge[p,q] for p,q in edge if p==v and q!=2 and (p,q) not in chosen) for v in vertices}
        W,V=prod(I[v] for v in vertices if v!=r),prod(O.values())
        t={v:edge[v,2].bit_length()-1 for v in vertices}
        B={}
        def build(v):
            options=[build(u) for u in child[v]]
            B[v]=t[v]+sum(B[u] for u in child[v])
            return [(v,)]+[sum(parts,()) for parts in product(*options)]
        sets=build(r)
        assert X[r]*W<2**B[r]*V<2*X[r]*W
        stats['trees']+=1
        stats['extra_at_root']+=int(I[r]>1)
        for A in range(1,a+1):
            if (2**A+1)%r: continue
            for d in range(1,2*A+1):
                m={v:(2*d*B[v]+A)//(2*A) for v in vertices}
                b={v:d*B[v]-A*m[v] for v in vertices}
                if (len(vertices)+1)*max(map(abs,b.values()))>=A: continue
                n={v:m[v]-sum(m[u] for u in child[v]) for v in vertices}
                assert min(n.values())>=0
                def poly(v):
                    return O[v]*2**t[v]*x**n[v]*prod(poly(u)/I[u] for u in child[v])-1
                G=Poly(W*poly(r),x,domain='ZZ')
                assert G.eval(1)==X[r]*W and G.degree()<=m[r]
                Rd=max(abs(b[r]-sum(b[v] for v in S)) for S in sets)
                test(G,A,d,m[r],Rd,len(sets)*W*V,r,W)
print('Known',dict(stats))
stats.clear()
# Artificial polynomials with repeated common factors and a surviving positive
# root. The surviving factor at 1 is divisible by 2^A+1 for d even.
for A,d,k in product([1,2,4,8],[2,4,6],[2,3,4]):
    p=2**A+1
    H=1+2**A*x**d
    G=Poly(H**k*(2**(2*A)*x**d-1),x,domain='ZZ')
    assert gcd(p,2**A-1)==1 and G.eval(1)==p**(k+1)*(2**A-1)
    test(G,A,d,G.degree(),A*d,2**(k+1),p,2**A-1)
print('Synthetic',dict(stats))
