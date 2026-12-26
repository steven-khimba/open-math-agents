"""Enumerate every seed-rooted partial payment tree in the five examples."""
from collections import Counter
import ast
from pathlib import Path
from math import prod, gcd
from itertools import product
from sympy import Poly, symbols
x=symbols('x')
tree=ast.parse(Path(__file__).with_name('check_height.py').read_text())
known=ast.literal_eval(next(t.value for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='known'))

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
    stats=Counter()
    while todo:
        chosen=todo.pop()
        if chosen in seen: continue
        seen.add(chosen)
        vertices={q for p,q in chosen}
        todo.extend(chosen|{(u,v)} for u,v in edge if u in vertices and v!=2 and v not in vertices)
        r=next(q for p,q in chosen if p==2)
        P=edge[2,r]
        child={u:[q for p,q in chosen if p==u] for u in vertices}
        I={v:prod(edge[p,q] for p,q in edge if q==v and (p,q) not in chosen) for v in vertices}
        O={v:prod(edge[p,q] for p,q in edge if p==v and q!=2 and (p,q) not in chosen) for v in vertices}
        W,V=prod(I.values()),prod(O.values())
        t={v:edge[v,2].bit_length()-1 for v in vertices}
        B={}
        def build(v):
            options=[build(u) for u in child[v]]
            B[v]=t[v]+sum(B[u] for u in child[v])
            return [(v,)]+[sum(parts,()) for parts in product(*options)]
        sets=build(r)
        l=sum(not c for c in child.values())
        assert l==max(map(len,sets))
        assert P*W<2**B[r]*V<2*P*W
        stats['trees']+=1
        stats['max vertices']=max(stats['max vertices'],len(vertices))
        stats['max leaves']=max(stats['max leaves'],l)
        stats['extra inputs']+=int(W>1)
        for d in range(1,2*a+1):
            m={v:(2*d*B[v]+a)//(2*a) for v in vertices}
            b={v:d*B[v]-a*m[v] for v in vertices}
            if (l+1)*max(map(abs,b.values()))>=a: continue
            n={v:m[v]-sum(m[u] for u in child[v]) for v in vertices}
            assert min(n.values())>=0
            E=max(abs(sum(b[v] for v in S)) for S in sets)
            assert P<=(2*len(sets)*W*V)**d*2**(2*E)*d or 2**a<=2**abs(b[r])*(4*W*d)**d
            def poly(v):
                return O[v]*2**t[v]*x**n[v]*prod(poly(u)/I[u] for u in child[v])-1
            G=Poly((W//I[r])*poly(r),x,domain='ZZ')
            assert G.eval(1)==P*W and G.degree()<=m[r]
            if m[r]: assert G.count_roots(0,1)>0
            H=Poly(1+2**a*x**d,x)
            K=H.gcd(G)
            L=H.exquo(K)
            if m[r]: assert K.degree()<m[r]
            u=min(b[r]-sum(b[v] for v in S) for S in sets)
            num,rem=divmod(abs(int(L.resultant(G)))*2**(-u),int(abs(L.LC()))**G.degree())
            assert rem==0 and 0<num<=(len(sets)*W*V)**d*2**(2*E)
            assert num%gcd(L.eval(1),G.eval(1))==0
            stats['systems']+=1
            stats['positive root']+=int(m[r]>0)
    print(prod(X.values()),dict(stats))
