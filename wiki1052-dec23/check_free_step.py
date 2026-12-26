"""Finite controls for FreeStep and SeedTrinomial. Run with Python 3 and SymPy."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd,prod
from sympy import Poly, symbols, ZZ, factorint
if not __debug__:raise RuntimeError('Enable assertions')
stats=Counter()
c=Q(53949,100000)
b=Q(51381,100000)
r=1/b
eta=Q(1,20000)
x=1/(6*r*(Q(2,3)+eta/2))
gamma=Q(1,3)+x*(1-r/3)
assert 2**r.numerator * (2+1/c).denominator**r.denominator > (2+1/c).numerator**r.denominator
assert gamma>Q(37845,100000) and 1-gamma==Q(1,2)+x*(r*(1+eta/2)-1)
print("r",r,"transition",x,"exponent",gamma,float(gamma))
def v2(n):return (n&-n).bit_length()-1
def power(q):return len(factorint(q))==1 and q>1
def subtree(paths,X):
    """All ways to stop, or continue to one whole child."""
    yield [X]
    for q in paths:
        if (X+1)%q==0:
            for tail in subtree(paths,q):yield [X]+tail
def compose(rows):
    a=1;v=0
    for g,d in rows:
        L=d<<g
        a*=L;v=v*L+1
        assert 0<v<a
    return a,v
def check_word(word,P):
    vals=[1]
    for g,d in word:
        vals.append((vals[-1]*d<<g)-1)
    assert vals[-1]==P
    for omit,(t,d) in enumerate(word):
        j=omit+1
        runs=[]
        while j<len(word):
            if word[j]!=(1,1):
                j+=1;continue
            i=j
            while j<len(word) and word[j]==(1,1):j+=1
            runs.append((j-i,i))
        h,i=max(runs,default=(0,len(word)))
        f,b0=compose(word[omit+1:i])
        u,v=compose(word[i+h:])
        F=f*vals[omit]*d;G=f+b0+1
        A,B,C=u*F,u*G,u-v
        assert vals[i]-1==(F<<t)-G
        assert P==(A<<(t+h))-(B<<h)+C
        assert A<<t>B>C>=1
        rem=prod(d<<g for g,d in word)>> (t+h)
        assert A<=rem and B<=2*rem and C<=rem
        stats['omissions']+=1
        stats['after interior omission']+=omit>0 and omit+1<len(word)
        stats['nonempty run']+=bool(h)
        stats['omitted branch']+=d>1
for n in [6,60,90,87360,146361946186458562560000]:
    factors=factorint(n);Y=2**int(factors[2])+1
    odd=[int(p**e) for p,e in factors.items() if p!=2]
    choices=[list(subtree(odd,X)) for X in odd if gcd(X,Y)>1]
    for family in product(*choices):
        used=sum(family,[])
        assert len(used)==len(set(used))
        assert prod(gcd(path[0],Y) for path in family)==Y
        for path in family:
            rows=list(reversed(path))
            coeff=[(a+1)//d for a,d in zip(rows,[1]+rows)]
            check_word([(v2(m),m>>v2(m)) for m in coeff],path[0])
        stats['known covers']+=1
for z in product([(1,1),(2,1),(1,3),(3,5),(9,1)],repeat=6):
    if z[0]==(1,1):continue
    a,v=compose(z)
    check_word(z,a-v)
    stats['synthetic words']+=1
# Exact integer polynomial computations. No claim that all test rows
# satisfy the unitary perfect identity. A genuine local common-factor
# example occurs for t=5 h=3, with input 31 and top 241.
X=symbols('X')
def poly(z):return Poly(z,X,domain=ZZ)
def result(a,delta,t,h,n,j,A,B,C):
    H=poly(1+(2**a)*X**delta)
    G=poly((A<<(t+h))*X**(n+j)-(B<<h)*X**j+C)
    K=H.gcd(G)
    if K.eval(0)<0:K=-K
    R=H.exquo(K)
    assert K.eval(0)==1 and K.eval(1)>0
    res=int(R.resultant(G))
    assert res!=0
    shift=max(0,a*(n+j)-delta*(t+h),a*j-delta*h)
    Z=Q(res<<shift,int(R.LC())**G.degree())
    assert Z.denominator==1 and Z.numerator
    common=gcd(int(R.eval(1)),int(G.eval(1)))
    assert int(Z)%common==0
    assert delta%gcd(int(K.eval(1)),int(R.eval(1)))==0
    g,N=K.degree(),n+j
    if g:
        m=gcd(delta,N,j)
        assert g in (m,2*m)
        T=poly(X*G.diff().as_expr())
        ell=1
        if K.gcd(T).degree():
            assert K.gcd(T).degree()==g==m and 3*g<=N
            ell=2
            T=poly(X*T.diff().as_expr())
            stats['double roots']+=1
        if g<N:
            assert 2*(N-ell*g)>=g
            stats['proper shared factors']+=1
        else:
            assert j==n==m and ell==1
        rest=G.exquo(K**ell)
        common=gcd(int(K.eval(1)),int(rest.eval(1)))
        assert int(T.eval(1))%common==0
        z=int(K.resultant(T))
        scale=(g*shift+delta-1)//delta
        cleared=Q(z<<scale,int(K.LC())**T.degree())
        assert cleared and cleared.denominator==1 and int(cleared)%common==0
        stats['derivative resultants']+=1
        stats['nontrivial derivative gcd']+=common>1
    if K.degree()>0 and j>0:
        assert K.degree()<=2*gcd(n+j,j)
        if n==j and K.degree()>=j:
            assert (A**delta)<<((t+h)*delta)==(C**delta)<<(a*(n+j))
            assert (B*B) * (1<<(2*h)) in [q*A*C*(1<<(t+h)) for q in (1,2)]
            stats['balanced common phases']+=1
    stats['common factors']+=K.degree()>0
    stats['resultants']+=1
    return int(K.eval(1))
for h in range(1,12):
    t=h+2;a=3*(h+1)
    P=(1<<(t+h))-(2<<h)+1
    assert (2**a+1)%P==0 and result(a,3,t,h,1,1,1,2,1)==P
    if h==3:
        rows=[1+(2**t-2)*2**j for j in range(h+1)]
        assert all(map(power,rows))
        print("common-root path",rows,"a",a)
    # A second phase case whose normalized middle coefficient is sqrt(2).
    result(4*h+2,4,h+1,h,1,1,1,2,1)
for a,delta,n,j in product(range(2,14),range(1,7),range(1,5),range(4)):
    t=max(1,(a*n+delta//2)//delta)
    h=(a*j+delta//2)//delta
    for A,B,C in [(1,2,1),(3,5,3),(5,7,5)]:
        if A<<t>B:result(a,delta,t,h,n,j,A,B,C)
for D in range(1,11):
    result(D,1,2*D,2*D,2,2,1,2,1)
    result(D,1,2*D,0,2,0,1,2,1)
for D in range(1,21,2):
    # (u+1)(4u^2-4u+1) has a common divisor at u=2^D for odd D.
    result(D,1,2*D,D,2,1,4,3,1)
assert stats['double roots']>=10 and stats['nontrivial derivative gcd']>=10
print(dict(stats))
