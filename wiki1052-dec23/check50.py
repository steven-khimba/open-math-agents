"""Exact local checks with costs exponentiated and cubed."""
from fractions import Fraction as F
from itertools import product
from sympy import factorint, isprime, n_order, divisors, totient
if not __debug__: raise RuntimeError("Enable assertions")
# L=2^(3 lambda), U=2^(3 mu), U²=L*8 for the strong choices.
cases=0
for name,L,U2 in [('even',F(81,2),F(324)),('odd',F(27,8),F(64)),('strong',F(81,8),F(81))]:
    for t,k,x,c3,c5 in product([1,2],range(5),[1,3,5,7,9,65],range(5),range(5)):
        if name=='even' and t==2: continue
        if not (k+c3+c5) and x<=64: continue
        if t==2 and x==1 and not (c3+c5): continue
        if name=='strong' and t==2 and (k,x,c3,c5) in [(1,3,0,0),(0,1,1,0)]:continue
        active=not(t==1 and x==1 and k+c3+c5==1)
        W3=F(x**3)*(729/L)**c3*(15625/L)**c5
        assert W3**2*U2**k >= (8**t*L**active)**2,(name,t,k,x,c3,c5)
        cases+=1
print(cases,'exact local cost comparisons')
levels=0
for a in range(3,502,2):
    D=int(n_order(2,a))
    for d in divisors(a):
        for m in {d,d//3 if d%3==0 else d}:
            r=int(n_order(2,m)) if m>1 else 1
            assert D%r==0 and D*m<=a*r
            levels+=1
print(levels,'order comparisons')
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    a=f.pop(2)
    Y=2**a+1
    V=F(1,Y)
    H=1
    c=0
    for p,e in f.items():
        z=p**e+1
        if Y%p==0:
            V*=p**e
            c+=(z & -z).bit_length()-1
        else:H*=z//(z & -z)
    assert V.denominator==1 and V*H<=F(n*2**c,8**a)
print('5 exact size comparisons')
budgets=0
for Q in [32,33,127,10**8]:
    for q in [Q,Q+1,3*Q]:
        for e in range(2,101):
            lower=F(q**e,2 if e%2==0 else q+1)
            assert lower**2>=F(Q,2)**(e+1)
            budgets+=1
    assert Q**2>=4*F(Q,2)
print(budgets,'repeated nonseed budget checks')
