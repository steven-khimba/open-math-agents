"""Independently compress every pair in the FreeTree fixtures. Python 3 + SymPy."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product
from fractions import Fraction as Q
from math import prod
from collections import Counter
import runpy
from pathlib import Path
from sympy import Poly, symbols, ZZ
if not __debug__:
    raise RuntimeError("Enable assertions")

stats=Counter()
def check_pair(X,t,U,children,root,real):
    def walk(v):
        yield v
        for w in children[v]:
            yield from walk(w)
    tree=list(walk(root))
    parents={w:v for v in tree for w in children[v]}
    def ancestors(v):
        while True:
            yield v
            if v==root:break
            v=parents[v]
    for b,c in combinations(tree,2):
        paths=[list(ancestors(v)) for v in (b,c)]
        active=set(paths[0]+paths[1])
        common=next(v for v in paths[0] if v in paths[1])
        chain=common==b
        assert common!=c
        side=[w for v in active for w in children[v] if w not in active]
        assert sorted(list(active)+[z for w in side for z in walk(w)])==sorted(tree)
        d={v:U[v]*prod(X[w] for w in children[v] if w not in active) for v in active}
        def mult(v):return d[v]<<t[v]
        def compose(rows):
            u,v=1,0
            for z in rows:u,v=u*mult(z),v*mult(z)+1
            assert 0<=v<u
            return u,v
        def arm(v):
            u,r=compose(list(ancestors(v))[1:paths[(b,c).index(v)].index(common)])
            return u*d[v],u+r
        upper=list(ancestors(common))[1:]
        h,l=0,len(upper)
        for start,v in enumerate(upper):
            end=start
            while end<len(upper) and mult(upper[end])==2:end+=1
            if end-start>h:h,l=end-start,start
        u,r=compose(upper[:l])
        V,w=compose(upper[l+h:])
        if chain:
            A,C=arm(c)
            z=lambda T,S:u*(d[b]*S*(A*T-C)-1)-r
            B=u*d[b]
            poly=lambda T,S:B*A*T*S-B*C*S-(u+r+1)
            T,S=1<<t[c],1<<t[b]
        else:
            A,C=arm(b)
            B,D=arm(c)
            u,r=u*mult(common),u+r
            assert 1<=r<u
            z=lambda T,S:u*(A*T-C)*(B*S-D)-r
            rem=u*C*D-r-1
            assert rem>=0 and ((rem==0)==(C==D==1 and r==u-1))
            if rem==0:stats['vanishing join constant']+=1
            poly=lambda T,S:u*A*B*T*S-u*A*D*T-u*B*C*S+rem
            T,S=1<<t[b],1<<t[c]
        assert V*((poly(T,S)<<h)+1)-w==X[root]
        for x,y in [(T,S),(0,0),(1,0),(0,1),(1,1)]:
            assert poly(x,y)==z(x,y)-1
        stats[('actual' if real else 'synthetic')+(' chain' if chain else ' fork')]+=1
        stats['nonempty top run']+=h>0

with redirect_stdout(StringIO()):
    runpy.run_path(str(Path(__file__).with_name('check_free_tree.py')),init_globals=dict(pair_callback=check_pair))

# Check reciprocal symmetry exactly by powering to the degree.
x=symbols('x')
def poly(z):return Poly(z,x,domain=ZZ)
def test(G,degree,expected):
    G=poly(G)
    assert G.degree()==degree
    if G.TC()!=1:return
    top=int(G.LC())
    if top&(top-1):return
    def eq(i):
        u,v=int(G.nth(i)),int(G.nth(degree-i))
        return u*v>=0 and abs(u)**degree*top**(degree-i)==abs(v)**degree*top**i
    if not all(eq(i) for i in range(degree+1)):return
    stats['reciprocal candidates']+=1
    if not expected:
        negatives=[abs(int(c)) for c in G.all_coeffs() if c<0]
        assert len(negatives)>=2 or any(c//(c&-c)>=3 for c in negatives)
        for mult in range(1,5):
            H=poly(1+top**mult*x**(degree*mult))
            assert not H.rem(G.sqf_part()).is_zero
            stats['negative divisibility tests']+=1
    else:
        H=poly(1+2**12*x**3)
        assert H.rem(G).is_zero and G.eval(1)==241
        stats['positive divisibility tests']+=1
test(1+2**8*x**2-16*x,2,True)
for i,j,k in product(range(1,4),repeat=3):
    for t,s,h in product(range(2,5),repeat=3):
        T,S,R=(1<<t)*x**i,(1<<s)*x**j,(1<<h)*x**k
        test(1+R*((T-1)*S-2),i+j+k,False)
        if t!=s:
            test(1+R*(2*(T-1)*(S-1)-2),i+j+k,False)
            test(1+R*(4*(T-1)*(S-1)-2),i+j+k,False)
        stats['index tuples']+=1
beta,eta=Q(36937,100000),Q(1,20000)
q=(2+eta)/(4*beta)
assert 1<q and Q(3,4)+q*Q(18468,100000)<1
assert stats['negative divisibility tests']>0 and stats['nonempty top run']>0
print("q",q,"threshold",1/(4*q),float(1/(4*q)))
print(dict(stats))
