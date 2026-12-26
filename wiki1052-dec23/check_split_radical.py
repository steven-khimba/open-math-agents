from math import isqrt

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def val(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

count=0
exceptions=set()
for q in primes(97):
    for l in primes(13)[1:]:
        if q==l: continue
        d=next((d for d in range(1,l) if pow(q,d,l)==l-1),None)
        if not d: continue
        for i in range(1,5):
            x=q**(d*l**(i-1))
            h=(x**l+1)//(x+1)
            assert h%2 and val(h,l)==1
            if h<=l:
                exceptions.add((q,l,i))
                continue
            assert h//l % (l**i)==1
            for r in primes(300):
                if r!=l and h%r==0:
                    order=next(k for k in range(1,r) if pow(q,k,r)==1)
                    assert val(order,l)==i
                    count+=1
assert exceptions=={(2,3,1)}
print('Small prime witnesses checked',count,'exceptions',exceptions)
