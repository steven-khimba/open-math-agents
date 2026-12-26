"""Small divisors of Fermat numbers and obstructions to perfect powers."""
from check_three_small_power import check_even_powers
from sympy import isprime, primerange
from check_four_relaxed import prime_powers

def not_power(x,bound):
    # For every possible prime exponent, exhibit an obstruction in a finite field.
    max_aux=0
    for l in primerange(2,bound+1):
        for h in range(1,10000):
            q=h*l+1
            if isprime(q) and pow(x,h,q) not in (0,1):
                max_aux=max(max_aux,q)
                break
        else: raise AssertionError(l)
    return max_aux

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check_even_powers()
    candidates={}
    for p in prime_powers(16806286):
        if not isprime(p): continue
        x,b=2,1
        while (p-1)%(2*b)==0:
            if x==p-1:candidates.setdefault(b,[]).append(p)
            x=x*x%p
            b*=2
    print(candidates)
    for b,L in sorted(candidates.items()):
        F=2**b+1
        if b<=16:
            assert L==[F]
        elif b<=64:
            r=L[0]
            assert isprime(F//r) and F%r==0
            print('pair',r,F//r)
        else:
            r=L[0]
            Q=F//r
            assert F%r==0 and Q%r!=0 and Q>2**132
            print('cofactor',b,r,'largest auxiliary',not_power(Q,b//((4*b).bit_length()-1)))
    for p in [17,257,65537]:
        for k in range(1,7):
            x=p**(1<<k)
            v=(x+1)//2
            def reject(t):
                return any(t%r==0 and t%(r*r)!=0 and t>r for r in primerange(3,50000))
            if reject(v):continue
            print('surviving first step',p,k,v.bit_length())
            assert reject((v+1)//2) and (v+1)%p!=0
            if v==41761:
                assert isprime(v)
            else:
                assert v>2**132
                print('not a power, largest auxiliary',not_power(v,v.bit_length()))
