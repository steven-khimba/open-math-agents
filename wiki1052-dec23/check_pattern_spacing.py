"""Finite tests of the common modulus and nonzero determinant."""
from math import gcd,lcm,prod,isqrt
from itertools import combinations
from sympy import isprime,n_order
def odd(n):
    return n//(n&-n)

total=composite=singular=orders=0
for mod in range(3,256,2):
    for k in (2,3,4):
        for shifts in combinations(range(5),k):
            def P(x):
                return 2*prod((x<<b)-1 for b in shifts)-2
            roots=[j for j in range(1,38) if P(1<<j)%mod==0]
            if len(roots)<k+1:continue
            for m in range(min(4,len(roots)-k)):
                xs=roots[m:m+k+1]
                det=prod((1<<(v-u))-1 for u,v in combinations(xs,2))
                assert det%mod==0
                total+=1
                composite+=not isprime(mod)
                singular+=all(((1<<(v-u))-1)%mod for u,v in combinations(xs,2))

second=0
for b in range(1,16):
    entries=[]
    for i in range(2,18):
        p=2*((1<<i)-1)*((1<<(i+b))-1)-1
        if not isprime(p): continue
        d=int(n_order(2,p))
        if d%2:continue
        g=odd(d)
        assert ((1<<(i+b))-(1<<b)-1)%g==0
        entries.append((i,d,g))
        orders+=1
    for (i,d,u),(j,e,v) in combinations(entries,2):
        a=lcm(d,e)
        g=gcd(u,v)
        assert g*a>=d*e//((d//u)*(e//v))
        if g==1:continue
        L=isqrt(j-i)
        vals=[(1<<r)*((1<<b)+1)**s*(1<<(b*(L-s))) for r in range(L+1) for s in range(L+1)]
        assert len(set(vals))==len(vals)>j-i
        assert len({x%g for x in vals})<=j-i
        assert g<1<<((b+2)*L)
        second+=1
print(dict(determinants=total,composite=composite,no_single_difference=singular,
           seed_orders=orders,second_collisions=second))
# Three distinct powers of two modulo 21 all solve the same monic quadratic.
xs=[1,2,8]
assert all((x-1)*(x-2)%21==0 for x in xs)
ds=[v-u for u,v in combinations(xs,2)]
assert all(d%21 for d in ds) and prod(ds)%21==0
print("composite control",21,xs,ds)
rect=0
for b in range(1,21):
    for D in range(1,201):
        V=isqrt(D//b)
        W=D//(V+1)
        assert (V+1)*(W+1)>D
        assert (W+(b+1)*V)**2<=9*b*D
        rect+=1
cross=0
for i in range(2,20):
    for j in range(i,22):
        for b in range(1,10):
            for c in range(1,10):
                if (i,b)==(j,c):continue
                g=gcd((1<<(i+b))-(1<<b)-1,(1<<(j+c))-(1<<c)-1)
                z=((1<<b)+1)*(1<<(j-i+c))-((1<<c)+1)*(1<<b)
                assert z and z%g==0 and abs(z)<1<<(j-i+b+c+1)
                cross+=1
print('rectangles',rect,'cross offsets',cross)
