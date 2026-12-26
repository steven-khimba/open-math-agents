from sympy import factorint,isprime
from math import prod
if not __debug__: raise RuntimeError
def v(n):
    k=0
    while n%3==0:
        k+=1
        n//=3
    return k
for j in range(1,6):
    n=3**j
    count=nontrivial=strong=0
    for p in range(5,500,6):
        x=p**(n//3)
        A=(x*x-x+1)//3
        if A.bit_length()>158:break
        Q=factorint(A)
        assert prod(q**e for q,e in Q.items())==A
        total=0
        for q,e in Q.items():
            assert isprime(q) and (q-1)%n==0 and pow(-p,n//3,q)!=1
            a=next(i for i in range(n) if pow(-p,i,q)==pow(2,(q-1)//n,q))
            total+=a*e
            if a and v(a)<j-1:strong+=1
        assert (total-(n//3)*((p+1)//3))%n==0,(j,p,total)
        nontrivial+=int(total%n!=0)
        count+=1
    print(j,count,'products',nontrivial,'nontrivial',strong,'individual stronger symbols',flush=True)
