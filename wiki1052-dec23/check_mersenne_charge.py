from math import prod
from sympy import factorint
if not __debug__:
    raise RuntimeError('Assertions required')
indices=[3,5,7,13,17,19,31,61,89]
cases=0
for mask in range(1,1<<len(indices)):
    I=[i for k,i in enumerate(indices) if mask>>k&1]
    m=2**min(I)
    for b in range(2,13):
        A=b+sum(I)
        p=2**b*prod(2**i-1 for i in I)-1
        assert 20*m*(2**A-p)<=27*2**A
        cases+=1
for i in range(2,20):
    m=2**i
    assert (m-1)**(m//2)>=2**(i*m//2-1)
    l=max(3, (1120*m-1512)//2187+1)
    l+=(3-l)%4
    assert m<=2*(l-1)
print(cases,'loss tests and 18 Bernoulli and rounding checks passed')
def odd(x): return x//(x&-x)
def t(x): return (x&-x).bit_length()-1
def charge(p,e):
    i=min((t(q+1) for q in factorint(odd(p+1))),default=t(p+1))
    F=(p**e+1)//(p+1)
    B=sum(t(q+1) for q in factorint(F))
    assert 2**i<=2*(e-1) and B>=i*2**(i-1)-1
    return i
assert charge(3,3)==2
for n in [6,60,90,87360,146361946186458562560000]:
    E=factorint(n)
    X={p:p**e for p,e in E.items()}
    assert prod(x+1 for x in X.values())==2*n
    S=set(factorint(X[2]+1))
    T=set(E)-S-{2}
    R={z for z in T if all((X[q]+1)%z for q in S)}
    D={p for p in T if E[p]>1}
    G={p for p in set(E)-{2} if E[p]>1 and all(E[q]==1 and odd(q+1)==1 for q in factorint(odd(X[p]+1)))}
    I=[charge(p,E[p]) for p in G]
    assert len(set(I))==len(I) and sum(i*(2**(i-1)+1)-1 for i in I)<=E[2]+1
    Z,r=divmod(prod(odd(X[q]+1) for q in T),prod(X[q] for q in R))
    W=prod(odd(X[q]+1) for q in R)
    assert r==0 and 3**len(D-G)<=4*Z*W
    print(n,'exceptional',sorted(G),'remaining repeated nonseeds',sorted(D-G))
