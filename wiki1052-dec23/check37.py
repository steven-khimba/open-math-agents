"""Finite controls for Orders37. These do not test the height theorems."""
from math import lcm
from sympy import factorint, n_order, isprime

for n in (6,60,90,87360,146361946186458562560000):
    f = {int(p):int(e) for p,e in factorint(n).items()}
    a=f[2]
    Y=2**a+1
    J=sum(v for p,v in factorint(a).items() if p!=2)
    odds = {p**e:p for p,e in f.items() if p!=2}
    heads = sorted(x for x in odds if (x+1)//2 not in odds)
    L=1
    updates=0
    simple=1
    for x in heads:
        h=0
        y=x
        while 2*y-1 in odds:
            y=2*y-1
            h+=1
        p=odds[y]
        if not isprime((x+1)//2):
            c=v=1
            for q,b in factorint((x+1)<<h).items():
                c*=int(q)**(b%3)
                v*=int(q)**(b//3)
            assert c*v**3-(2**(h+1)-1)==p**f[p]
        if y==p and Y%p==0:
            order=int(n_order(2,p))
            assert order&-order==2*(a&-a)
            new=lcm(L,order)
            if L>1:
                assert (new//L)%2
            updates+=int(new>L)
            L=new
            simple*=p
            assert pow(2,L,simple)==1 and (2*a)%L==0
    assert updates<=J+1
    print(n, 'updates', updates,'limit',J+1,'lcm',L)
