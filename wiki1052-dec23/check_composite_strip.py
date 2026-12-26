"""Small exact divisor covers. All configurations, including imprimitive periods."""
from itertools import combinations
from math import gcd,lcm
from fractions import Fraction
from sympy import symbols,Poly
def rotate(v,l):
    return ((v<<1)&((1<<l)-1))+(v>>(l-1))
def orbit(v,l):
    R={v}
    while (v:=rotate(v,l)) not in R: R.add(v)
    return min(R),len(R)
def classify(x,b,l,j):
    levels=[]
    for i in range(j):
        level=[]
        for k in range(b):
            v=sum(((x>>(i+j*(k+b*t)))&1)<<t for t in range(l))
            if v: level.append(orbit(v,l))
        levels.append(tuple(sorted(level)))
    return min(tuple(levels[i:]+levels[:i]) for i in range(j))
def genus(b,l,j,H):
    n=b*l*j
    def perm(x,f):
        return sum(1<<f(i) for i in range(n) if (x>>i)&1)
    def zero(i): return i-i%j+(i+1)%j
    def swap(i): return i+j if i%(b*j)==0 else i-j if i%(b*j)==j else i
    def rot(i): return (i+b*j)%n if i%(b*j)==0 else i
    data={}
    for choice in combinations(range(n),H):
        x=sum(1<<i for i in choice)
        key=classify(x,b,l,j)
        if sum(map(len,key))<2: continue
        def weight(f):
            v=perm(x,f)
            k=1
            while v!=x:
                v=perm(v,f)
                k+=1
            return 1-Fraction(1,k)
        delta=weight(zero)+weight(lambda i:(i+1)%n)+(b-1)*weight(swap)+weight(rot)-2
        data[key]=data.get(key,0)+delta
    for key,value in data.items():
        assert value%2==0
        if value<=0:
            L=lcm(*(r for level in key for _,r in level))
            assert b==2 and (L,H*L//l) in [(3,2),(4,2),(4,3),(6,5)],(key,value)
    return len(data),sum(v<=0 for v in data.values())
cases=[genus(b,l,j,h) for b in [2,4,6,10] for l in range(1,9) for j in range(1,6)
       if b*l*j<=18 for h in range(2,b*l//2)]
print('covers, components with multiple occupied groups, low genus',len(cases),*map(sum,zip(*cases)))
out=[]
for L,h in [(3,2),(4,2),(4,3),(6,5)]:
    D=2*L
    for m in range(2,3*D//h+1):
        for j in range(1,m):
            if h*m*(m-1)<=D*j*(m-j)-m+1 and 3*h*m*m>D*j*(3*m-2*j):
                out.append((L,h,m,j))
assert out==[(4,3,2,1),(6,5,2,1)]
print('numerical exceptions',out)
x,A,B=symbols('x A B')
for L in (4,6):
    k=L//2
    v=k-1
    N=Poly((x**L-A**2)*(x**L-B**(L//v)),x)
    R=N.exquo(Poly((x**k-A)*(x**v-B),x))
    print(L,R.rem(Poly(x**k-A,x)),R.rem(Poly(x**v-B,x)))
